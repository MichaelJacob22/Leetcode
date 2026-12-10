class Solution:
    def canCompleteCircuit(self, gas, cost):
        st=0
        total=0
        tank=0

        for i in range(len(gas)):
            a=gas[i]-cost[i]

            tank+=a
            total+=a

            if tank<0:
                st=i+1
                tank=0
        
        return st if total>=0 else -1