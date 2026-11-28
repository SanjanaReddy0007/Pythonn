
n = input()
lst = []

for i in range(n):
    command = input().split()

    if command[0] == 'insert':
        first = int(command[0])
        sec = int(command[1])
        lst.insert(first , sec)

    else if(command[0] == 'append'):
        val = command[1]
        lst.append(val)
    else if(command[0] == 'pop'):
        lst.pop();
    else if (command[0] == 'sort'):
        lst.sort()
    else:
        print(lst)

        