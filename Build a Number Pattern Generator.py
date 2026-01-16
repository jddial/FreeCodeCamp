def number_pattern(n):
    line = ''
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    if n < 1:
        return 'Argument must be an integer greater than 0.'
    for i in range(1, n):
        line += str(i) + " "
    line += str(n)    
    return line

print(number_pattern(12))

programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
print(programming_languages.index('Python', 3))