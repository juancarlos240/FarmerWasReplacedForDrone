	
def check_harvest():
	if get_pos_y() % 2 == 0:
		if get_pos_x() % 2 == 0:
			if can_harvest():
				harvest()
				plant(Entities.Tree)
			else :
				if get_water() < 0.5:
					use_item(Items.Water)
	else:
		if get_pos_y() % 2 != 0:
			if get_pos_x() % 2 != 0:
				if can_harvest():
					harvest()
					plant(Entities.Tree)
				else :
					if get_water() < 0.5:
						use_item(Items.Water)
	
	



def move_origin():
	x = get_pos_x()
	y = get_pos_y()
	for i in range(y):
		move(South)
	
def main():
	move_origin()
	for i in range(8):
		for j in range(8):
			check_harvest()
			move(East)
		move(North)
		for l in range(get_world_size() / 2):
			move(West)
	