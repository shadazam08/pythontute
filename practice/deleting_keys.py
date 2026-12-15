"""
We have the following dictionary containing details:
user = {
    'user_name': 'My_user_name',
    'password': 'test@123',
    'email': 'my_user@example.com ',
    'address': 'ABC road, 11111',
    'country': 'US',
}

Delete the sensitive information from the dictionary present in a
list sensitive_info = ['password', 'address']
"""

user = {
    'user_name': 'My_user_name',
    'password': 'test@123',
    'email': 'my_user@example.com ',
    'address': 'ABC road, 11111',
    'country': 'US',
}

sensitive_info = ['password', 'email','phone']

for i in sensitive_info:
    if i in user:
        print(f"DELETED => key: {i}, Value: {user[i]}")
        user.pop(i)
    else:
        print(f"{i} is not in the dictionary")
print(user)