signups=[
    "ravi@gmail.com",
    "sashi@gmail.com",
    "deep@gmail.com",
    "rohan@gmail.com",
    "deep@gmail.com"
]

def dup(signups):
    seen=set()
    unique=[]

    for email in signups:
        if email not in seen:
            unique.append(email)
            seen.add(email)
    return unique


result=dup(signups)
print(result)