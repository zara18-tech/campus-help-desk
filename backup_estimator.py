def ask(message, kind=float):
    value = kind(input(message))
    while value <= 0:
        value = kind(input("Must be above 0. " + message))
    return value

total = 0
for number in range(1, ask("Number of files: ", int) + 1):
    total = total + ask("Size of file " + str(number) + " in MB: ")
space = ask("Available storage in GB: ") * 1024
speed = ask("Speed in Mbps: ")
if total > space:
    print("The backup does not fit")
elif total > space * 0.8:
    print("The backup fits. Warning: low space")
else:
    print("The backup fits")
print("Total size:", total, "MB")
print("Estimated time:", total * 8 / speed, "seconds")
