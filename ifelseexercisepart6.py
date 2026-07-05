tamil=int(input())
english=int(input())
maths=int(input())
science=int(input())
social=int(input())
sub=(tamil+english+maths+science+social)/5
if(sub<=35):
    print("additional class is required")
else:
    print("you are good to go")
