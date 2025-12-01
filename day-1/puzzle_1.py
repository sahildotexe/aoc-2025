DIAL_START = 50

def get_position(direction,position,steps):
    if direction == "R":
        return (position + steps) % 100
    elif direction == "L":
        return (position - steps) % 100

def main():
    actual_position = DIAL_START
    password = 0
    with open("input_1_1.txt", "r") as file:
        for line in file:
            move = line.strip()
            direction = move[0]
            steps = int(move[1:])
            actual_position = get_position(direction, actual_position, steps)
            if actual_position == 0:
                password += 1

    print(f"Password: {password}")

if __name__ == "__main__":
    main()