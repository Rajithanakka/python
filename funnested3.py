def teks():
    print("teks academy")
    def kphb():
        print("this is one of the branch in kphb")
    kphb()
teks()

def arth1(x):
    def arth2(y):
        return x*y
    return arth2
print(arth1(20)(30))