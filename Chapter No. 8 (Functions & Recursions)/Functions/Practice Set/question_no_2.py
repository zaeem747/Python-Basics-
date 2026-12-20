def check_result(marks):
    if marks<0:
        return "Something Went Wrong"
    elif marks>=50:
        return "Pass"
    else:
        return "Fail"

result = check_result(-1)
print(result)