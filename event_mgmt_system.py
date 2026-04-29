from datetime import datetime,date

# Allocation of memory for temp db
events = {}

# Adding new events Function
def add_event():
    event_name = input("Enter the Event name: ")
    date_input = input('Enter the event date (YYYY-MM-DD): ')

    try:
        # used .date() to remove timestamp but keep only date
        # Convert string into datetime object by using `.strptime()`
        event_date = datetime.strptime(date_input,'%Y-%m-%d').date()

        

    except ValueError as e:
        print('Invalid date format.Please use YYYY-MM-DD')
        return # this return will exit the function

    events[event_name] = event_date
    print(f'🎉 Successfully added {event_name} to events!')


# Helper function to use as key function for sorting
def get_event_date(tup):
    # return the date from the (eventname, eventDate)
    return tup[1]


# To view the events
def list_events():
    if len(events) == 0:
        print(' No upcoming events!')
        return # will exit this function
    
    print('\n -----Upcoming Events-----')

    # Sort events by date using sorted() buildin function 
    # item() returns each key,value pair as tuples
    # key argument calls the user defined function which returns second element of tuple(date)
    sorted_events = sorted(events.items(),key=get_event_date)

    # Loop over our sorted_events list, calculate the number of days from today
    for e_name,e_date in sorted_events:
        today = date.today()
        days_remaining = (e_date - today).days

        print(f'{e_name} - {e_date} - {days_remaining} days until event!!')

def delete_events():
        event_to_delete = input('Enter the event name to be deleted:')

        if event_to_delete in events:
            del events[event_to_delete]
            print(f' Successfully deleted {event_to_delete} event!')
            return
        else:
            print('Event not in database, check the spelling!')
    
def main():
    
    while True:
        print('\n 🎶 Event Management System 🎤')
        print('1. Add Event')
        print('2. List Events')
        print('3. Delete Events')
        print('4. Quit')

        choice = input('Enter your choice: ')

        if choice == '1':
            # print(' Add Event')
            add_event()
        elif choice == '2':
            # print(' List Events')
            list_events()
        elif choice == '3':
            delete_events()
        elif choice == '4':
            print('🛑 Program has been closed. Goodbye')
            break
        else:
            print('Invalid Option.Try again.')

# This makes sure if imported function doesnot automatically run on import
if __name__ == '__main__':
    main()
