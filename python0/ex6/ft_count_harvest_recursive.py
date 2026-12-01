# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_count_harvest_recursive.py                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/01 13:28:41 by kisella         #+#    #+#               #
#  Updated: 2026/12/01 14:57:05 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_count_harvest_recursive():
    DaysLeft = input("Days left until harvest:")
    DaysLeft = int(DaysLeft)

    def recursive(days):
        if days <= DaysLeft:
            print("Day left until harvest:", days)
            recursive(days + 1)
        else:
            print("Harvest time !")
    recursive(1)
