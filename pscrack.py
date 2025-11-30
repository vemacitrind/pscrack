#!/usr/bin/env python3
import argparse
import itertools
import sys
import time

def parse_args():
    parser = argparse.ArgumentParser(description='Password cracker - generates password combinations')
    parser.add_argument('--names', nargs='+', required=True, help='List of names')
    parser.add_argument('--dates', nargs='+', help='List of dates (dd-mm-yyyy format)')
    parser.add_argument('--numbers', nargs='+', help='List of numbers')
    parser.add_argument('--output', '-o', default='passwords.txt', help='Output file (default: passwords.txt)')
    return parser.parse_args()

def process_dates(dates):
    processed = []
    for date in dates:
        parts = date.split('-')
        if len(parts) == 3:
            dd, mm, yyyy = parts
            processed.extend([dd, mm, yyyy, dd+mm, mm+yyyy, yyyy[-2:]])
    return processed

def get_case_variants(name):
    return [name.lower(), name.upper(), name.capitalize(), 
            ''.join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(name))]

def get_char_substitutions(text):
    variants = [text]
    substitutions = {'a': '@', 'o': '0', 'i': '!','s':'$','e':'3'}
    
    for original, replacement in substitutions.items():
        new_variants = []
        for variant in variants:
            new_variants.append(variant)
            if original in variant.lower():
                new_variants.append(variant.replace(original, replacement))
                new_variants.append(variant.replace(original.upper(), replacement))
        variants = new_variants
    
    return list(set(variants))

def process_names(names):
    processed = []
    surname = None
    first_name = None
    
    if len(names) >= 2:
        surname = names[0]
        first_name = names[1]
        processed.extend([surname, first_name, surname + first_name, first_name + surname])
        
        # Add remaining names as normal names
        if len(names) > 2:
            processed.extend(names[2:])
    else:
        processed.extend(names)
    
    # Add 3+3 splitting for 6-letter names
    final_processed = []
    for name in processed:
        final_processed.append(name)
        if len(name) == 6:
            first_half = name[:3]
            second_half = name[3:]
            final_processed.extend([first_half, second_half, first_half + second_half, second_half + first_half])
    
    return final_processed

def generate_passwords(names, dates, numbers):
    date_variants = process_dates(dates) if dates else []
    passwords = set()
    
    # Process names (handle surname/name, 3+3 splitting)
    processed_names = process_names(names)
    
    # Generate case and character substitution variants for names
    name_variants = []
    for name in processed_names:
        case_variants = get_case_variants(name)
        for variant in case_variants:
            name_variants.extend(get_char_substitutions(variant))
    
    # Basic combinations
    all_elements = name_variants + date_variants + (numbers or [])
    passwords.update(all_elements)
    
    # Advanced name + number combinations
    for name in name_variants:
        for num in (numbers or []) + date_variants:
            passwords.update([name + num, num + name])
    
    # Name + date combinations
    for name in name_variants:
        for date_part in date_variants:
            passwords.update([name + date_part, date_part + name])
    
    # Complex combinations with separators
    separators = ['', '_', '.', '@']
    for name in name_variants:
        for item in (numbers or []) + date_variants:
            for sep in separators:
                if sep:
                    passwords.update([name + sep + item, item + sep + name])
    
    return sorted(passwords)

def print_banner():
    banner = """
╔═══════════════════════════════════════╗
║           PASSWORD CRACKER            ║
║         Advanced Dictionary           ║
║            Generator v1.0             ║
╚═══════════════════════════════════════╝
                           by vemacitrind
"""
    print(banner)

def loading_bar(current, total, bar_length=50):
    percent = float(current) * 100 / total
    arrow = '-' * int(percent/100 * bar_length - 1) + '>'
    spaces = ' ' * (bar_length - len(arrow))
    sys.stdout.write('\r[%s%s] %d%%' % (arrow, spaces, percent))
    sys.stdout.flush()

def main():
    print_banner()
    args = parse_args()
    
    print("Generating password combinations...")
    passwords = generate_passwords(args.names, args.dates, args.numbers)
    
    print("\nFiltering passwords (min length: 6)...")
    filtered_passwords = [p for p in passwords if len(p) >= 6]
    
    print("Sorting by length...")
    sorted_passwords = sorted(filtered_passwords, key=len)
    
    print(f"\nSaving {len(sorted_passwords)} passwords to file...")
    with open(args.output, 'w') as f:
        for i, password in enumerate(sorted_passwords):
            f.write(password + '\n')
            if i % 100 == 0:
                loading_bar(i + 1, len(sorted_passwords))
                time.sleep(0.01)
    
    loading_bar(len(sorted_passwords), len(sorted_passwords))
    print(f"\n\nCompleted!")
    print(f"Generated: {len(passwords)} total combinations")
    print(f"Filtered: {len(sorted_passwords)} passwords (≥6 chars)")
    print(f"Saved to: {args.output}")

if __name__ == '__main__':
    main()