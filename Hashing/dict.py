users={}

users["ravi@gmail.com"]="Ravi Sharma"
users["riya@gmail.com"]="Riya Singh"
users["chirag@gmail.com"]="Chirag Patel"

print(users)
print(users["ravi@gmail.com"])  #   TC: O(1)
print("ravi@gmail.com" in users)  #   TC: O(1)
print(users.items())  #   TC: O(n)

#Use Safe Lookup to avoid KeyError
print(users.get("ravis@gmail.com","Not Found"))  #   TC: O(1)