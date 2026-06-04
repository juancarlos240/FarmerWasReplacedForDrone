for i in range(200):
	for j in range(get_world_size()):
		use_item(Items.Water)
		move(East)
	move(North)