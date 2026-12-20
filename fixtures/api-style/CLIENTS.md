# Clients

One client calls this API: the internal admin UI.
The UI issues about 300 requests a day.
There is no external client and no mobile client.
The UI uses three REST routes: list orders, get one order, mark an order packed.
