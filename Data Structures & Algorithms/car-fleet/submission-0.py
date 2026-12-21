class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleetstack = []

        for i in range(len(position)):
            pair = [position[i],speed[i]]
            fleetstack.append(pair)
        
        fleetstack.sort(reverse=True)

        fleets = []

        for c in fleetstack:
            time = (target-c[0])/c[1]
            if not fleets:
                fleets.append(time)
                continue
            if fleets:
                top = fleets[-1]
                fleets.append(time)
                if time <= top:
                    fleets.pop()
        
        return len(fleets)
                    



        