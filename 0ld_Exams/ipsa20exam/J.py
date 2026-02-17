'''
    SOCCER TOURNAMENT

    In this problem we consider a soccer tournament among n teams.
    The teams play m games. For each game among two teams A and B, we
    know the number of goals a and b scored by A and B, respectively.
    If the game ends in a draw, i.e. a == b, then both teams receive
    one point. Otherwise, the winning team receives 3 points and the
    loosing team 0 points.

    Input:

        The first line contains two integers n and m, separated by
        space, being the number of teams n and the number of mathes
        played m. Then follows n lines, each with a unique team name
        being a non-empty string only containing characters A-Z and
        _. Each team name has length at most 25. Then follows m lines,
        one for each match, of the form A B a b, where A and B are
        valid distinct team names and a and b are the number of goals
        scored by A and B respectively.

        2 <= n <= 20
        0 <= m <= n * (n - 1)

    Output:

        The output consists of n lines, the final ranking after all m
        games. Each line should contain a team name followed by the
        team's final points, separated by a space. The teams should be
        sorted in decreasing point order. If several teams have the
        same number of points, the teams should appear sorted
        alphabetically. All points and team names are separated by a
        space:

             Team1 point1 Team2 point2 ...

    Example:

      Input:  3 6
              A
              B
              C
              A B 3 1
              A C 1 2
              B C 2 0
              B A 1 0
              C A 2 1
              C B 5 1

      Output: C 9
              B 6
              A 3
3 6
A
B
C
A B 3 1
A C 1 2
B C 2 0
B A 1 0
C A 2 1
C B 5 1
'''
pass  # write your code here

n, m = map(int, input().split())#n= number of teams, m= number of games
teams = [input() for i in range(n)]
matches = [tuple(map(str, input().split())) for i in range(m)]

scoreboard = {team: 0 for team in teams}

for teamA, teamB, scoreA, scoreB in matches:
    if int(scoreA)==int(scoreB):
        scoreboard[teamA]+=1
        scoreboard[teamB]+=1
    if int(scoreA)>int(scoreB):
        scoreboard[teamA]+=3
    if int(scoreA)<int(scoreB):
        scoreboard[teamB]+=3
    
scoreboard = sorted(scoreboard.items(), key=lambda x: (-x[1], x[0]))

for team, points in scoreboard:
    print(f'{team} {points}')










#create scoreboard as dictionary:
# scoreboard = {}
# for team in teams:
#     scoreboard[team] = 0

# for match in matches:
#     if int(match[2]) > int(match[3]):
#         scoreboard[match[0]] -= 3 
#     if int(match[2]) == int(match[3]):
#         scoreboard[match[0]] -= 1
#         scoreboard[match[1]] -= 1
#     if int(match[2]) < int(match[3]):
#         scoreboard[match[1]] -= 3

# sorted_scoreboard = dict(sorted(scoreboard.items(), key=lambda x:x[1]))

# for team, points in sorted_scoreboard.items():
#     print(team, -points)