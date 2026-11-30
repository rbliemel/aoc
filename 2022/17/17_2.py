import time
st = time.process_time()

sc = 0 # shapecount
jc = 0 # jetcount
ch = []
ch.append(0b1111111) # define ground
tile = []
rc = len(ch)
slices = {}

shapes = {  0:[0b0011110],
            1:[0b0001000,0b0011100,0b0001000],
            2:[0b0011100,0b0000100,0b0000100],
            3:[0b0010000,0b0010000,0b0010000,0b0010000],
            4:[0b0011000,0b0011000]}



def printboard(board):
    for item in reversed(board):
        print(f"{item:07b}")

def check_move_side(board,height,tile):
    move_left_possible = True
    move_right_possible = True
    # Check move left and move right against Walls or obstacles
    for i,item in enumerate(tile):
        if (item >> 1) & board[height+i] != 0 or item % 2 == 1:
            move_right_possible = False
        if (item << 1) & board[height+i] != 0 or (item << 1) > 127:
            move_left_possible = False
    return move_left_possible,move_right_possible

def check_move_down(board,height,tile):
    move_down_possible = True
    for i,item in enumerate(tile):
        if item & board[height+i] != 0:
            move_down_possible = False
    return move_down_possible

def move_tile(tile,direction,right,left):
    tile_moved = []
    if direction == ">" and right:
        for i,item in enumerate(tile):
            item = item >> 1
            tile_moved.append(item)
        tile = tile_moved.copy()
        return tile
    elif direction == "<" and left:
        for i,item in enumerate(tile):
            item = item << 1
            tile_moved.append(item)
        tile = tile_moved.copy()
        return tile
    else:
        return tile
        
def land_tile(board,height,tile):
    for i,item in enumerate(tile):
        board[height+i] = board[height+i] | item
    return board    


with open('input_17','r') as f:
    jet = f.read()

jl = len(jet)
print(len(jet))
print(ch[0])


while sc < 10000: # Tile generating loop
    tile.clear()
    move_left_possible = True
    move_right_possible = True
    move_down_possible = True
    final = False
    final_flag = False
# generate shape:
#    print(shapes[sc%5])
    typ = sc%5
    tile=shapes[typ].copy()
#    print(f"New Tile:{tile}")
    if len(ch) < rc+8:
        for i in range(8):
            ch.append(0b0000000)
#    print(rc)
#    print(f"Tiletyp:{typ}, Tile:{tile}")
#    print(ch)
    fc = rc + 3  # (start to fall from here)
    while True: # Moving Loop
        airflow = jet[jc%jl]
        jc = jc + 1
        move_left_possible, move_right_possible = check_move_side(ch,fc,tile)
        tile = move_tile(tile,airflow,move_right_possible,move_left_possible)
        move_down_possible = check_move_down(ch,fc-1,tile)

#        print(f"{fc},{tile},{airflow},{jc},{move_right_possible},{move_left_possible},{move_down_possible},{final_flag}")


        
        if  move_down_possible:
            fc = fc - 1
        else:
            break    

    ch = land_tile(ch,fc,tile)

    rc = max(rc,fc+len(tile))

    sc = sc + 1

    if sc > 0:
        key = tuple(ch[rc-1247:rc]) # geraten bis (int(1e12)-sc)%Höhenunterschied auf Null kam: 1247
        if key != () and key in slices:
            sd = sc - slices[key][0]
            hd = rc - slices[key][1]
            print(f"Repetition at:{sc},{rc}, {key}, {slices[key]}, Shapedifferenz:{sd}, Höhendifferenz:{hd}")
            break
           
        else:
            slices[key] = (sc,rc)

#printboard(ch)

re = (int(1e12)-sc)%sd
rh = ((int(1e12)-sc)//1745)*hd+rc-1

print(rh)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")