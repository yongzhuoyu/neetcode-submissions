class CountSquares:

    def __init__(self):
        #Initialise a hashmap to store (x, y) -> occurence count 
        self.hashmap = {}

    def add(self, point: List[int]) -> None:
        #Convert the point into a tuple 
        coordinate = tuple(point)
        if coordinate not in self.hashmap:
            self.hashmap[coordinate] = 0
        self.hashmap[coordinate] += 1 

    def count(self, point: List[int]) -> int:
        #Extract the query coordinate 
        query_x, query_y = tuple(point)
        total = 0
        #Iterate through stored coordinates and their occurence 
        for (x, y), count in self.hashmap.items():
            #Look for a point with the same x-coordinate but a different y coordinate 
            if x != query_x or y == query_y:
                continue 
            
            #Calculate the vertical side length 
            side = abs(query_y - y)

            frequencies_1 = 0
            frequencies_2 = 0
            #Count sqaures extending left 
            if (query_x - side, query_y) in self.hashmap and (x - side, y) in self.hashmap:
                count_1 = self.hashmap[(query_x - side, query_y)]
                count_2 = self.hashmap[(x - side, y)]
                count_3 = self.hashmap[(x , y)]
                #Calculate frequencies for all 3 corners 
                frequencies_1 = count_1 * count_2 * count_3 

            #Count squares extending right 
            if (query_x + side, query_y) in self.hashmap and (x + side, y) in self.hashmap:
                count_1 = self.hashmap[(query_x + side, query_y)]
                count_2 = self.hashmap[(x + side, y)]
                count_3 = self.hashmap[(x , y)]
                #Calculate frequencies for all 3 corners 
                frequencies_2 = count_1 * count_2 * count_3

            total += (frequencies_1 + frequencies_2)
        return total