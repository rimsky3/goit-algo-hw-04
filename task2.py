import turtle


def koch_curve(t, order, size):
    """
    Рекурсивна функція для малювання кривої Коха
    """

    # Базовий випадок
    if order == 0:
        t.forward(size)
    else:
        size /= 3

        koch_curve(t, order - 1, size)
        t.left(60)

        koch_curve(t, order - 1, size)
        t.right(120)

        koch_curve(t, order - 1, size)
        t.left(60)

        koch_curve(t, order - 1, size)


def draw_koch_snowflake(order, size):
    """
    Малює сніжинку Коха
    """

    screen = turtle.Screen()
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()

    # Початкова позиція
    t.goto(-size / 2, size / 3)
    t.pendown()

    # Малюємо 3 сторони сніжинки
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    turtle.done()


def main():

    # Введення рівня рекурсії
    level = int(input("Введіть рівень рекурсії: "))

    # Розмір сніжинки
    size = 300

    draw_koch_snowflake(level, size)


if __name__ == "__main__":
    main()
