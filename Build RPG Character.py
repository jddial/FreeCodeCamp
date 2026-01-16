full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):

    if not isinstance(name, str):
        return 'The character name should be a string'
    elif name == '':
        return 'The character should have a name'
    elif len(name) > 10:
        return 'The character name is too long'
    elif ' ' in name:
        return 'The character name should not contain spaces'
    

    stats = [strength, intelligence, charisma]
    
    if not all(isinstance(v, int) for v in stats):
        return 'All stats should be integers'
    
    for val in stats:
        if val < 1:
            return 'All stats should be no less than 1'
        elif val > 4:
            return 'All stats should be no more than 4'
        elif sum(stats) != 7:
            return 'The character should start with 7 points'
        
    def stat_line(label, value):
        return f"{label} {full_dot * value}{empty_dot * (10 - value)}"
    

    return f"{name}\n{stat_line('STR', strength)}\n{stat_line('INT', intelligence)}\n{stat_line('CHA', charisma)}"  

print(create_character('ren', 4, 2,1))
