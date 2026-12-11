# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_data.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/09 12:27:20 by kisella         #+#    #+#               #
#  Updated: 2026/12/11 12:42:50 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

class Plants:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(self.name, ":", self.height, ",", self.age)


p1 = Plants("Rose", "25cm", "13 days old")
p2 = Plants("Purlple Orchid", "24cm", "22 days old")
p3 = Plants("Sunflower", "32cm", "29 days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    p1.show()
    p2.show()
    p3.show()
