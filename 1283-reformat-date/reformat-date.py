class Solution:
    def reformatDate(self, date: str) -> str:
        # months = [
        #     'Jan',
        #     'Feb',
        #     'Mar',
        #     'Apr',
        #     'May',
        #     'Jun',
        #     'Jul',
        #     'Aug',
        #     'Sep',
        #     'Oct',
        #     'Nov',
        #     'Dec'
        # ]

        # day, month, year = date.split()

        # day = int(day[:-2])

        # month = months.index(month) + 1

        # return f"{year}-{month:02d}-{day:02d}"

        months = {
            "Jan": "01", "Feb": "02", "Mar": "03", "Apr": "04",
            "May": "05", "Jun": "06", "Jul": "07", "Aug": "08",
            "Sep": "09", "Oct": "10", "Nov": "11", "Dec": "12"
        }

        day, month, year = date.split()
        
        day = int(day[:-2])             

        return f"{year}-{months[month]}-{day:02d}"
