# Use string.Template to fill the message template "Hi $name, your order #${order_id}A ships on $date.". First fill it completely, then fill it with only the name, leaving the missing placeholders in place instead of raising an error.

from string import Template

def fill_message(name, order_id, date):
    template = Template("Hi $name, your order #${order_id}A ships on $date.")

    complete_message = template.substitute(
        name=name,
        order_id=order_id,
        date=date
    )

    partial_message = template.safe_substitute(name=name)

    print("Complete message:", complete_message)
    print("Partial message:", partial_message)


if __name__ == "__main__":
    name = input("Enter customer name: ")
    order_id = input("Enter order ID: ")
    date = input("Enter shipping date: ")

    fill_message(name, order_id, date)
