def lineup(artists, set_times):

    """"
    create a dictionary
    - artists : length is same as set_times

    use loop : for loop
    for i in range(len(artists))
    - We can use index i to get the time
    set_times[i]

    - 
    """ 

    map = {}

    for i in range(len(artists)):
        if artists[i] not in map:
            map[artists[i]] = set_times[i]
    return map

""""
CHATGPT MADE LINEUP2
"""""
def lineup2(artists, set_times):
    artist = {}
    for name, time in zip(artists, set_times):  # use zip to pair correctly
            if name in artist:
                artist[name] = time  # overwrite if already exists
            else:
                artist[name] = time  # or just assign — same effect here

    return artist

def get_artist_info(artist, festival_schedule):
    """
        - we don't need a new dictionary
        - We don't need any loop

        key: artist 
        value: festival_schedule for the artist if exist 

        fest_sche = {'name': "akali'}
        sce = fest_sche['name']
        now sce = 'akali'
    """

    if artist in festival_schedule:
        schedule = festival_schedule[artist]
        return schedule
    
    else:
        return {'message': 'Artist not found'}

         
def total_sales(ticket_sales):
    #  Just use counter
    # More of sum problem
    count = 0
    for ticket in ticket_sales:
        count += ticket_sales[ticket]
    return count


ticket_sales = {"Friday": 200, "Saturday": 1000, "Sunday": 800, "3-Day Pass": 2500}

print(total_sales(ticket_sales))