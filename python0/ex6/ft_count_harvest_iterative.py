# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_count_harvest_iterative.py                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: kisella <kisella@student.42.fr>           +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/01 13:29:34 by kisella         #+#    #+#               #
#  Updated: 2026/12/01 14:23:03 by kisella         ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def ft_count_harvest_iterative():
    DaysLeft = input("Days until harvest:")
    DaysLeft = int(DaysLeft)
    i = 1
    i = int(i)
    for i in range(i, DaysLeft+1):
        print("Day:", i)
    if i == DaysLeft:
        print("Harvest time !")
