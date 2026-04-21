class Event:
    def __init__(self, title, date, event_id):
        self._title = title
        self._date = date
        self._event_id = event_id
        self._participants = []

    @property
    def event_id(self):
        return self._event_id

    def add_participant(self, participant):
        self._participants.append(participant)

    def get_participants(self):
        return self._participants

    def get_info(self):
        return f"{self._event_id}: {self._title} ({self._date}) | Учасників: {len(self._participants)}"

    def __str__(self):
        return self.get_info()


class Participant:
    def __init__(self, name, participant_id):
        self._name = name
        self._participant_id = participant_id
        self._events = []

    @property
    def participant_id(self):
        return self._participant_id

    def register_event(self, event: Event):
        self._events.append(event)

    def get_info(self):
        events = ", ".join([event.event_id for event in self._events]) or "Немає подій"
        return f"{self._name} (ID: {self._participant_id}) | Події: {events}"

    def __str__(self):
        return self.get_info()


class Conference:
    def __init__(self):
        self._events = []
        self._participants = []

    def add_event(self, event: Event):
        self._events.append(event)

    def register_participant(self, participant: Participant):
        self._participants.append(participant)

    def find_event(self, event_id):
        for event in self._events:
            if event.event_id == event_id:
                return event
        return None

    def find_participant(self, participant_id):
        for p in self._participants:
            if p.participant_id == participant_id:
                return p
        return None

    def register_to_event(self, event_id, participant_id):
        event = self.find_event(event_id)
        participant = self.find_participant(participant_id)

        if not event:
            print("Подію не знайдено.")
            return

        if not participant:
            print("Учасника не знайдено.")
            return

        event.add_participant(participant)
        participant.register_event(event)
        print("Учасника записано на подію.")

    def show_all_events(self):
        for event in self._events:
            print(event)

    def show_all_participants(self):
        for p in self._participants:
            print(p)

    def show_event_participants(self, event_id):
        event = self.find_event(event_id)

        if not event:
            print("Подію не знайдено.")
            return

        participants = event.get_participants()
        if not participants:
            print("Немає учасників.")
            return

        for p in participants:
            print(p)