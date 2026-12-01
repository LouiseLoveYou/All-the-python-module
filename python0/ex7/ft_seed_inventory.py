# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_seed_inventory.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/01 15:17:42 by kisella         #+#    #+#               #
#  Updated: 2026/12/01 15:38:56 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    name = seed_type.capitalize()
    if unit == "packets":
        print(name, "seeds:", quantity, "packets available")
    elif unit == "grams":
        print(name, "seeds:", quantity, "total")
    elif unit == "area":
        print(name, "seeds:", "cover", quantity, "square meters")
