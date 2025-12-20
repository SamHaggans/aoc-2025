class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    @classmethod
    def parse_from_str(c, st):
        (x, y, z) = (int(a) for a in st.strip().split(","))
        return Point(x, y, z)
    
    def distance(self, other):
        return abs(other.x - self.x) ** 2 + abs(other.y - self.y) ** 2 + abs(other.z - self.z) ** 2
    

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y and self.z == other.z
    
    def __hash__(self):
        return hash(self.x) + hash(self.y) + hash(self.z)
    
    def __str__(self):
        return f"{self.x},{self.y},{self.z}"
    
    def __repr__(self):
        return f"{self.x},{self.y},{self.z}"


class PointUnions:

    def __init__(self):
        self.unions_to_points: dict[int, list[Point]] = {}
        self.point_to_union: dict[Point, int] = {}
        self.union_count = 0

    def add_point_alone(self, p):
        self.unions_to_points[self.union_count] = [p]
        self.point_to_union[p] = self.union_count
        self.union_count += 1

    def add_point(self, p, union_index):
        self.unions_to_points[union_index].append(p)
        self.point_to_union[p] = union_index

    def get_point_union(self, p):
        if p in self.point_to_union:
            return self.point_to_union[p]
        return None
    
    def merge_unions(self, u1, u2):
        u2_points = self.unions_to_points[u2]
        for point in u2_points:
            self.point_to_union[point] = u1
            self.unions_to_points[u1].append(point)
        del self.unions_to_points[u2]

    def get_unions_sorted(self):
        sort = list(reversed(sorted(self.unions_to_points.items(), key=lambda union:len(union[1]))))
        return sort
    
    def union_counts(self):
        return len(self.unions_to_points)
        



def main(filename):
    points: list[Point] = []
    with open(filename, "r") as f:
        for row, line in enumerate(f.readlines()):
            points.append(Point.parse_from_str(line))

    distances: dict[tuple[Point, Point], int] = {}

    for p1 in points:
        for p2 in points:
            if p1 == p2:
                continue
            if (p2, p1) in distances:
                continue
            distances[(p1, p2)] = p1.distance(p2)

    sorted_distances = sorted(distances.items(), key=lambda val: val[1])

    unions = PointUnions()
    for point in points:
        unions.add_point_alone(point)

    for i in range(100000000):
        (p1, p2) = sorted_distances[i][0]
        p1union = unions.get_point_union(p1) 
        p2union = unions.get_point_union(p2) 
        if p1union is not None:
            if p2union is not None:
                if p1union == p2union:
                    continue
                else:
                    unions.merge_unions(p1union, p2union)
                    if unions.union_counts() == 1:
                        print(p1, p2)
                        break
            else:
                unions.add_point(p2, p1union)
                
                if unions.union_counts() == 1:
                    print(p1, p2)
                    break
        elif p2union is not None:
            unions.add_point(p1, p2union)
            if unions.union_counts() == 1:
                print(p1, p2)
                break
        else:
            unions.add_point_alone(p1)
            p1union = unions.get_point_union(p1)
            unions.add_point(p2, p1union)
            
            if unions.union_counts() == 1:
                print(p1, p2)
                break
    
    print(p1.x * p2.x)
    # std = unions.get_unions_sorted()
    # u1 = len(std[0][1])
    # u2 = len(std[1][1])
    # u3 = len(std[2][1])
    # print(u1 * u2 * u3)
    

            


            

if __name__ == "__main__":
    main("input.txt")