# Build a Computer class that is “composed” of a CPU object and a RAM object, rather than inheriting from them.

class CPU:
    def __init__(self, processor):
        self.processor = processor

    def display_cpu(self):
        print("Processor:", self.processor)


class RAM:
    def __init__(self, size):
        self.size = size

    def display_ram(self):
        print("RAM:", self.size, "GB")


class Computer:
    def __init__(self, processor, ram):
        self.cpu = CPU(processor)
        self.ram = RAM(ram)

    def display_details(self):
        self.cpu.display_cpu()
        self.ram.display_ram()


processor = input("Enter processor name: ")
ram = int(input("Enter RAM size (GB): "))

computer = Computer(processor, ram)

print("\nComputer Details:")
computer.display_details()
