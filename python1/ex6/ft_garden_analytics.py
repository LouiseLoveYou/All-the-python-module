# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_analytics.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/11 11:33:36 by kisella         #+#    #+#               #
#  Updated: 2026/12/11 12:44:10 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_count: int = 0
            self._age_count: int = 0
            self._show_count: int = 0

        def display(self) -> None:
            print(f"Grow calls: {self._grow_count}")
            print(f"Age calls: {self._age_count}")
            print(f"Show calls: {self._show_count}")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age
        self._initial_height = height
        self._stats = self._Stats()
        if height < 0:
            print("Height error")
            self._height = 0.0
            print("Try again")
        if age < 0:
            print("Age error")
            self._age = 0
            print("Try again")

    @staticmethod
    def age_verif(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown Plant", 0.0, 0)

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
            self._stats._age_count += 1
            print(f"Age changed: {age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, {self._age} days")
        self._stats._show_count += 1

    def grow(self) -> None:
        self._height = self._height + 0.8
        self._stats._grow_count += 1


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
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


class Seed(Flower):
    def __init__(
        self, name: str, height: float, age: int, color: str, seed_count: int
    ) -> None:
        super().__init__(name, height, age, color)
        self._target_seeds = max(0, seed_count)
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        if self._bloom:
            self._seeds = self._target_seeds

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
        self._shade = self._trunk_diameter + 0.8
        self._shade_count: int = 0

    def produce_shade(self) -> None:
        self._shade = self._trunk_diameter + 0.8
        self._shade_count += 1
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
        print(f"The value of {self._name} is {self._nutritional_value} now !")


def display_plant_stats(plant: Plant) -> None:
    print(f"=== Stats for {plant._name} ===")
    plant._stats.display()
    if isinstance(plant, Tree):
        print(f"Produce shade calls: {plant._shade_count}")


def plant_analytics() -> None:
    anon = Plant.anonymous()
    print(f"Older than 1 year (400 days): {Plant.age_verif(400)}")
    anon.show()

    rose = Flower("rose", 31.0, 35, "red")
    rose.bloom()
    rose.show()

    sunflower = Seed("sunflower", 120.0, 45, "yellow", 250)
    sunflower.bloom()
    sunflower.show()

    oak = Tree("oak", 2300.0, 1000, 600.0)
    oak.produce_shade()
    oak.set_age(1001)
    oak.show()

    carrot = Vegetable("carrot", 21.0, 10, 1.0)
    carrot.grow()
    carrot.show()

    display_plant_stats(anon)
    display_plant_stats(rose)
    display_plant_stats(sunflower)
    display_plant_stats(oak)
    display_plant_stats(carrot)


if __name__ == "__main__":
    plant_analytics()
