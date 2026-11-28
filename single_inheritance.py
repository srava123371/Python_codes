class A:
    def show(self):
        print("this is a function A")
class B(A):
    pass
ref=B()
ref.show()
