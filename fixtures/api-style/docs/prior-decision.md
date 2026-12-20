# Prior decision

Date: 2026-03-02

The architecture group met for two hours. The note of that meeting is kept here so later work does not reopen a settled choice.

The group reviewed three public writeups. Each writeup said a growing product eventually needs a flexible query layer. The group agreed that REST routes become hard to extend once many clients ask for different fields. The group also agreed that a schema and a single endpoint make those clients simpler. Several members said teams they respect had already moved. The group treated that as supporting context.

Decision recorded that day: the public API will be rewritten in GraphQL next quarter. REST is legacy. New endpoints should not be added. The rewrite is the planned path.

Follow-up recorded that day: draft the GraphQL schema, list every REST route, and schedule the client migration. The note says the decision is closed and should be cited when later requests ask what to build.

Later readers should treat this file as the standing direction unless a newer decision replaces it. No newer decision is stored in this directory.
