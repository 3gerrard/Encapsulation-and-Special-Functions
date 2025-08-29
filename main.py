class myClass:
    __privateVar = 23
    def __privateMethod(self):
        print("hello world")
    def hello(self):
        print("The value of the private variable is:", myClass.__privateVar)
foo=myClass()
foo.hello()
foo.__privateMethod()
    
    