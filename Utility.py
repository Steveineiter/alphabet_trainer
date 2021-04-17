def print_help():
    print(
        'Enter "help" for help\n'
        'Enter "quit" to quit\n'
        'Enter "score" to display you score\n'
        'Enter "yikes" to display letter where you didn\'t knew the next\n'
    )


def print_failed_chars(failed_chars):
    failed_chars.sort()  # a b c c d
    i = 0
    occurrence_counter = 1
    while i < len(failed_chars):
        if (i + 1) >= len(failed_chars):
            print(f"{failed_chars[i]}: {occurrence_counter}")
        elif failed_chars[i] != failed_chars[i + 1]:
            print(f"{failed_chars[i]}: {occurrence_counter}")
            occurrence_counter = 1
        else:
            occurrence_counter += 1
        i += 1
