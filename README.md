# Magic Chess Tournament Arbiter

A Python-based tournament arbiter program that processes draft transaction logs for an online magic chess league. The program validates game moves, tracks match statistics, and generates a formatted match summary report.

## Project Description

In this magic chess league, each piece type is tracked like inventory. Every piece has a unique ID, a point value, and a limited quantity available for drafting. After a tournament round, a transaction log file records which pieces were attempted to be acquired.

The program acts as the tournament arbiter by:
- Reading the transaction log from a text file
- Validating each draft attempt against the piece pool
- Detecting **invalid piece selections** — pieces that were never part of the match pool
- Detecting **over-draft attempts** — requests that exceed the available quantity of a piece
- Tracking match statistics including total points, unique pieces used, and piece popularity
- Generating a formatted match summary report as a text file

## How to Run the Program

### Prerequisites
- Python 3.x installed on your machine

### Steps
1. Clone or download this repository
2. Make sure the following files are in the **same folder**:
   - `magic_chess.py`
   - `transactions.txt`
3. Open a terminal and navigate to the project folder
4. Run the program:
   ```
   python magic_chess.py
   ```
5. The program will generate a `report.txt` file in the same folder containing the match summary

### Transaction Log Format
Each line in `transactions.txt` should follow this format:
```
piece_id, quantity
```
For example:
```
1, 1
3, 2
XYZ99, 1
5, 3
```

## Technologies Used
- **Python 3** — core programming language
- **File I/O** — reading transaction logs and writing summary reports
- **Data Structures** — dictionaries, lists, and sets for efficient data tracking
