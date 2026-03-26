"""
* Name         : <Magic Chess: Extra Credit Assignment>
* Author       : <Thae Thae Aung>
* Created      : <03/17/2026>
* Course       : CIS189
* IDE          : <Visual Studio Code>
* Description  : <The program reads a transaction file of pieces acquried in a magic chess round and generates the summary information of the round.>
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""
def obtain_piece_information():
  """The function is for hiding the information(id, point_value and quantity) about pieces and returning the information."""
  piece_information = {1: [1,1], 2: [2,2], 3: [3,3], 4: [4,4], 5: [5,5],
                      6: [6,6], 7: [7,7],8: [8,8], 9: [9,9], 10: [10,10]}
  
  return piece_information

def read_log():
  """The function reads the transaction log and return the information(piece_id and quantity of it was drafted or attempted to draft)."""
  log_information = []
  with open("transactions.txt", "r") as file:
    for line in file:
      id, quantity = line.strip().split(", ")
      try:
        id = int(id)
        quantity = int(quantity)
      except:
        try:
          quantity = int(quantity)
        except:
          continue
      log_information.append([id, quantity])
  return log_information

def check_attempt(piece_information, log_information):
  """The function checks invalid draft attempts and perform operations to return the summary information of a magic chess round."""
  total_point = 0
  invalid_selection_attempt = 0
  over_draft_attempt = 0
  total_number_of_attempts = 0
  unique_pieces_used = set()
  popularity = {}

  for key, value in log_information:
    if key not in piece_information:
      invalid_selection_attempt += 1
        
    elif value > piece_information[key][1]:
      over_draft_attempt += 1
    else:
      piece_information[key][1] -= value 
      total_point += piece_information[key][0] * value
      popularity[key] = popularity.get(key, 0) + 1
      unique_pieces_used.add(key)
    
    total_number_of_attempts += 1  
    
  return [total_point, total_number_of_attempts,unique_pieces_used, invalid_selection_attempt, over_draft_attempt, popularity]

def do_report(total_point, total_number_of_attempts, unique_pieces_used, invalid_selection_attempt, over_draft_attempt, popularity):
  """The functoin generates a report about summary of one magic chess round."""
  print("Magic Chess Round Report".center(50))
  print(f"Total Point:\t\t\t\t{total_point}")
  print(f"Number of Draft Attempts:\t\t{total_number_of_attempts}")
  print(f"Uniqued Pieces Used:\t\t\t{unique_pieces_used}")
  print(f"Invalid Selections:\t\t\t{invalid_selection_attempt}")
  print(f"Over-draft Attempts:\t\t\t{over_draft_attempt}")
  
  max_value = max(popularity.values())
  most_popular_piece = max(key for key, value in popularity.items() if value == max_value)
  print(f"The most popular piece:\t\t\t{most_popular_piece}")        
          
  answer = input("Do you want to download a txt file? If yes, enter \"y\", if no, enter any key:")

  try:
    if answer == "y":
      with open("report.txt", "w") as file:
        file.write("Magic Chess Round Report".center(50) + "\n")
        file.write(f"Total Point:\t\t\t\t{total_point}\n")
        file.write(f"Number of Draft Attempts:\t\t{total_number_of_attempts}\n")
        file.write(f"Uniqued Pieces Used:\t\t\t{unique_pieces_used}\n")
        file.write(f"Invalid Selections:\t\t\t{invalid_selection_attempt}\n")
        file.write(f"Over-draft Attempts:\t\t\t{over_draft_attempt}\n")
        file.write(f"The most popular piece:\t\t\t{most_popular_piece}\n")
  except ValueError:
    print("There is an ValueError exception.")
  else:
    pass

def main():
  #filling the information
  piece_information = obtain_piece_information()

  # reading the log
  log_information = read_log()

  #checking the invalid attempts and acquiring the data to do report for sucessful drafts
  total_point, total_number_of_attempts, unique_pieces_used, invalid_selection_attempt, over_draft_attempt, popularity = check_attempt(piece_information, log_information)

  #make the report
  do_report(total_point, total_number_of_attempts, unique_pieces_used, invalid_selection_attempt, over_draft_attempt, popularity)
    

if __name__ == "__main__":
  main()