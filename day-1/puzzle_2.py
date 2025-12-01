DIAL_START = 50

def count_zeros_right(position, steps):
    return (position + steps) // 100

def count_zeros_left(position, steps):
    if position == 0:
        return steps // 100
    else:
        if steps >= position:
            return 1 + (steps - position) // 100
        else:
            return 0

def main():
    position = DIAL_START
    password = 0
    
    with open("input_1_2.txt", "r") as file:
        for line in file:
            move = line.strip()
            if not move:
                continue
            direction = move[0]
            steps = int(move[1:])
            
            if direction == "R":
                password += count_zeros_right(position, steps)
                position = (position + steps) % 100
            elif direction == "L":
                password += count_zeros_left(position, steps)
                position = (position - steps) % 100
    
    print(f"Password: {password}")

if __name__ == "__main__":
    main()
