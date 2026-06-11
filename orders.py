menu = {
    'mutton biriyani': 400,
    'mutton curry': 250,
    'mutton fry': 200,
    'salad': 150,
    'ice cream': 60
}
print('Welcome to our hotel 🙏🙏🙏')
print('Items available are:')
for key, value in menu.items():
    print(key, ':', value)
order_total = 0
order_list = []
while True:
    order_item = input('\nEnter your order (or type NO to finish): ').lower()
    if order_item == 'no':
        break
    elif order_item in menu:
        order_total += menu[order_item]
        order_list.append(order_item)
        print(f'✅ {order_item} added! Running total: ₹{order_total}')
    else:
        print('Item not found in menu. Please try again.')
if order_list:
    print('\nYour Order Summary')
    for item in order_list:
        print(f'{item} : ₹{menu[item]}')
    print(f'Total bill: ₹{order_total}')
    print('Thank you 🙏')
else:
    print('you ordered 0 items Goodbye! 🙏')