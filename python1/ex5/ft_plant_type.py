# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_type.py                                  :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/10 12:51:14 by kisella         #+#    #+#               #
#  Updated: 2026/12/11 12:43:40 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age
        self._initial_height = height
        if height < 0:
            print("Height error")
            self._height = 0
            print("Try again")
        if age < 0:
            print("Age error")
            self._age = 0
            print("try again")

    def set_height(self, height: float) -> None:
        if height < 0:
            print("Height update rejected !")
            print(f"{self._name}: invalid height, can't be negative")
        else:
            self._height = height
            print(f"Height changed: {height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print("Age update rejected !")
            print(f"{self._age}: invalid age, can't be negative")
        else:
            self._age = age
            print(f"Age changed: {age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(
            f"{self._name}: {round(self._height, 1)}cm, "
            f"{self._age} days old"
        )

    def grow(self) -> None:
        self._height = self._height + 0.8


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloom = False

    def show(self) -> None:
        super().show()
        if not self._bloom:
            print("Not fully bloom yet !")
            print(f"Color: {self._color}")
        else:
            print("Fully bloom !")
            print(f"Color: {self._color}")

    def bloom(self) -> None:
        if self._age > 30:
            self._bloom = True
            print(f"The flower is blooming in {self._color}")
        else:
            print("Let the flower some time to grow")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
        self._shade = self._trunk_diameter + 0.8

    def produce_shade(self) -> None:
        self._shade = self._trunk_diameter + 0.8
        print(f"The shade produced by {self._name} is {self._shade}")

    def show(self) -> None:
        super().show()
        print(f"The shade produced by {self._name} is {self._shade}")


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age: int, nutritional_value: float
    ) -> None:
        super().__init__(name, height, age)
        self._nutritional_value = nutritional_value

    def grow(self) -> None:
        super().grow()
        self._nutritional_value = self._nutritional_value + 0.5
        print(
            f"The value of {self._name} is {self._nutritional_value} now !"
        )


def plant_type() -> None:
    rose = Flower("rose", 31, 35, "red")
    oak = Tree("oak", 2300, 1000, 600)
    carrot = Vegetable("carrot", 21, 10, 1)

    rose.bloom()
    rose.show()

    oak.produce_shade()
    oak.show()

    carrot.grow()
    carrot.show()


if __name__ == "__main__":
    plant_type()
