import tkinter as tk


def calc():
    root = tk.Tk()
    root.title("Calculator")

    title = tk.Label(root, text="Calculator")
    title.config(font=("Arial", 20))

    display = tk.StringVar(value="0")

    result_box = tk.Entry(
        root,
        width=20,
        font=("Arial", 24),
        textvariable=display,
        state="readonly",
        readonlybackground="white",
        foreground="black",
        justify="right"
    )

    def setDisplay(number):
        if display.get() == "0":
            display.set(number)
        else:
            display.set(display.get() + number)
        return number

    def operator(operator):
        if display.get() == "+":
            display.set(operator)
        else:
            display.set(display.get() + operator)
        return operator

    def caluclate(numberOne, numberTwo, operator):
            if operator == "+":
                return numberOne + numberTwo
            elif operator == "-":
                return numberOne - numberTwo
            elif operator == "*":
                return numberOne * numberTwo
            elif operator == "/":
                if numberTwo != 0:
                    return numberOne / numberTwo
                else:
                    return "Error"

    def getResult():
        expression = display.get()

        for op in ["+", "-", "*", "/"]:
            if op in expression:
                numbers = expression.split(op)
                result = caluclate(float(numbers[0]), float(numbers[1]), op)
                display.set(str(result))
                break


    def clearBox():
        display.set("0")

    innerframe = tk.Frame(root, background="grey", width=300, height=300)

    number_seven = tk.Button(innerframe, text="7",command=lambda: setDisplay("7"))
    number_eight = tk.Button(innerframe, text="8",command=lambda: setDisplay("8"))
    number_nine = tk.Button(innerframe, text="9",command=lambda: setDisplay("9"))

    number_four = tk.Button(innerframe, text="4",command=lambda: setDisplay("4"))
    number_five = tk.Button(innerframe, text="5",command=lambda: setDisplay("5"))
    number_six = tk.Button(innerframe, text="6",command=lambda: setDisplay("6"))

    number_one = tk.Button(innerframe, text="1",command=lambda: setDisplay("1"))
    number_two = tk.Button(innerframe, text="2",command=lambda: setDisplay("2"))
    number_three = tk.Button(innerframe, text="3",command=lambda: setDisplay("3"))
    clear = tk.Button(innerframe, text="C",command=lambda: clearBox())
    zero = tk.Button(innerframe, text="0", command=lambda: setDisplay("0"))
    plus = tk.Button(innerframe, text="+", command=lambda: operator("+"))
    minus = tk.Button(innerframe, text="-", command=lambda: operator("-"))
    divide = tk.Button(innerframe, text="/", command=lambda: operator("/"))
    multi = tk.Button(innerframe, text="*", command=lambda: operator("*"))
    equals = tk.Button(innerframe, text="=", command=getResult)
    number_eight.config(font=("Arial", 20))
    number_nine.config(font=("Arial", 20))
    number_seven.config(font=("Arial", 20))

    number_four.config(font=("Arial", 20))
    number_five.config(font=("Arial", 20))
    number_six.config(font=("Arial", 20))

    number_one.config(font=("Arial", 20))
    number_two.config(font=("Arial", 20))
    number_three.config(font=("Arial", 20))

    zero.config(font=("Arial", 20))
    plus.config(font=("Arial", 20))
    minus.config(font=("Arial", 20))
    divide.config(font=("Arial", 20))
    multi.config(font=("Arial", 20))
    clear.config(font=("Arial", 20))
    equals.config(font=("Arial", 20))
    number_seven.grid(row=0, column=0)
    number_eight.grid(row=0, column=1)
    number_nine.grid(row=0, column=2)

    number_four.grid(row=1, column=0)
    number_five.grid(row=1, column=1)
    number_six.grid(row=1, column=2)

    number_one.grid(row=2, column=0)
    number_two.grid(row=2, column=1)
    number_three.grid(row=2, column=2)

    zero.grid(row=3, column=1)

    plus.grid(row=3, column=0)
    minus.grid(row=3, column=2)
    divide.grid(row=4, column=1)
    multi.grid(row=4, column=0)

    equals.grid(row=5, column=1)
    clear.grid(row=4, column=2)

    title.pack()
    result_box.pack()
    innerframe.pack()

    root.mainloop()




if __name__ == "__main__":
    calc()