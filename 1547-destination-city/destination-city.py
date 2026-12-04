class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        # n = len(paths)

        # for i in range(n):
        #     candidate = paths[i][1]
        #     good = True

        #     for j in range(n):
        #         if paths[j][0] == candidate:
        #             good = False
        #             break
            
        #     if good:
        #         return candidate

        # return ""

        hasOutgoing = set()

        for i in range(len(paths)):
            hasOutgoing.add(paths[i][0])
        
        for i in range(len(paths)):
            candidate = paths[i][1]

            if candidate not in hasOutgoing:
                return candidate
        
        return ""