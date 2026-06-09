import random
import time

# Sample player data (name, nation, position, jersey number, iconic club, bio)
players = [
    ("Pele", "Brazil", "Forward", "10", "Santos", "Pele is regarded as one of the greatest football players of all time."),
    ("Diego Maradona", "Argentina", "Forward", "10", "Napoli", "Maradona is known for the 'Hand of God' goal and his incredible skill."),
    ("Cristiano Ronaldo", "Portugal", "Forward", "7", "Manchester United", "Ronaldo has won 5 Ballon d'Ors and is known for his exceptional fitness."),
    ("Lionel Messi", "Argentina", "Forward", "10", "Barcelona", "Messi is considered one of the greatest players in history, winning numerous Ballon d'Ors."),
    ("Zico", "Brazil", "Attacking Midfielder", "10", "Flamengo", "Zico was known as the 'White Pele' and was one of Brazil's greatest playmakers."),
    ("Ronaldinho", "Brazil", "Attacking Midfielder", "11", "Barcelona", "Ronaldinho was famous for his skill and flair, known for his magical footwork."),
    ("Zinedine Zidane", "France", "Midfielder", "5", "Real Madrid", "Zidane was a World Cup winner and known for his elegant style of play."),
    ("Ronaldo Nazario", "Brazil", "Forward", "9", "Real Madrid", "Ronaldo was a two-time World Cup winner and is regarded as one of the best strikers ever."),
    ("Thierry Henry", "France", "Forward", "14", "Arsenal", "Henry was one of the best forwards in Premier League history, known for his pace and finishing."),
    ("David Beckham", "England", "Midfielder", "7", "Manchester United", "Beckham is famous for his crossing ability and free kicks, as well as being a global icon."),
    ("George Best", "Northern Ireland", "Forward", "7", "Manchester United", "Best was known for his dribbling, flair, and natural talent."),
    ("Franz Beckenbauer", "Germany", "Defender", "5", "Bayern Munich", "Beckenbauer is regarded as one of the greatest defenders in football history."),
    ("Alfredo Di Stefano", "Argentina", "Forward", "9", "Real Madrid", "Di Stefano was one of the most influential players in Real Madrid's history."),
    ("Paolo Maldini", "Italy", "Defender", "3", "AC Milan", "Maldini is one of the best defenders to ever play the game, known for his leadership."),
    ("Roberto Baggio", "Italy", "Attacking Midfielder", "10", "Juventus", "Baggio is known for his skill and vision, as well as his iconic missed penalty in the 1994 World Cup final."),
    ("Cristiano Ronaldo", "Portugal", "Forward", "7", "Juventus", "Ronaldo is known for his prolific goalscoring and his athleticism."),
    ("Sergio Ramos", "Spain", "Defender", "4", "Real Madrid", "Ramos is a legendary defender and leader, known for his aerial ability and aggression."),
    ("Eusebio", "Portugal", "Forward", "13", "Benfica", "Eusebio was one of the greatest strikers of the 1960s and won the Ballon d'Or in 1965."),
    ("Gerd Muller", "Germany", "Forward", "9", "Bayern Munich", "Muller was one of the greatest goalscorers in football history."),
    ("Marco Van Basten", "Netherlands", "Forward", "12", "AC Milan", "Van Basten is regarded as one of the best strikers in the history of the game."),
    ("Bobby Charlton", "England", "Midfielder", "9", "Manchester United", "Charlton was an essential part of the 1966 World Cup-winning England squad."),
    ("Michel Platini", "France", "Midfielder", "10", "Juventus", "Platini is known for his passing, vision, and leadership on the field."),
    ("Carlos Alberto Torres", "Brazil", "Defender", "2", "Santos", "Carlos Alberto was known for his leadership and stunning goal in the 1970 World Cup final."),
    ("Steven Gerrard", "England", "Midfielder", "8", "Liverpool", "Gerrard was known for his leadership, passing, and important goals for Liverpool."),
    ("Frank Lampard", "England", "Midfielder", "8", "Chelsea", "Lampard was one of the best midfielders in Premier League history, known for his goalscoring and leadership."),
    ("Xavi Hernandez", "Spain", "Midfielder", "6", "Barcelona", "Xavi was the heart of Barcelona's midfield and one of the best passers in history."),
    ("Andres Iniesta", "Spain", "Midfielder", "8", "Barcelona", "Iniesta was known for his vision, dribbling, and being the hero of the 2010 World Cup final."),
    ("Wayne Rooney", "England", "Forward", "10", "Manchester United", "Rooney is known for his versatility, passion, and as Manchester United's all-time top scorer."),
    ("Kaká", "Brazil", "Attacking Midfielder", "22", "AC Milan", "Kaká was known for his incredible dribbling and playmaking ability, winning the Ballon d'Or in 2007."),
    ("Thiago Silva", "Brazil", "Defender", "2", "Chelsea", "Thiago Silva is regarded as one of the best defenders of his generation."),
    ("Neymar", "Brazil", "Forward", "11", "Paris Saint-Germain", "Neymar is known for his flair, dribbling, and goalscoring ability."),
    ("Luis Suarez", "Uruguay", "Forward", "9", "Barcelona", "Suarez is known for his clinical finishing and controversial moments on the field."),
    ("Kevin De Bruyne", "Belgium", "Midfielder", "17", "Manchester City", "De Bruyne is one of the best passers and playmakers of his generation."),
    ("Robert Lewandowski", "Poland", "Forward", "9", "Bayern Munich", "Lewandowski is regarded as one of the top strikers in the world."),
    ("Samuel Eto'o", "Cameroon", "Forward", "9", "Barcelona", "Eto'o is known for his incredible goalscoring record and success in multiple top leagues."),
    ("Riyad Mahrez", "Algeria", "Winger", "26", "Manchester City", "Mahrez is known for his dribbling, flair, and skill on the ball."),
    ("Harry Kane", "England", "Forward", "9", "Tottenham Hotspur", "Kane is known for his clinical finishing and as one of the top strikers in the Premier League."),
    ("Sadio Mané", "Senegal", "Winger", "10", "Liverpool", "Mané is known for his pace, dribbling, and ability to score important goals."),
    ("Virgil van Dijk", "Netherlands", "Defender", "4", "Liverpool", "Van Dijk is one of the top central defenders of the modern era, known for his composure and leadership."),
    ("Gerard Piqué", "Spain", "Defender", "3", "Barcelona", "Piqué was a key part of Barcelona's success, known for his defensive skills and leadership."),
    ("Alisson Becker", "Brazil", "Goalkeeper", "1", "Liverpool", "Alisson is known for his shot-stopping ability and being one of the best goalkeepers in the world."),
    ("Manuel Neuer", "Germany", "Goalkeeper", "1", "Bayern Munich", "Neuer is known for his sweeper-keeper style and incredible reflexes."),
    ("David De Gea", "Spain", "Goalkeeper", "1", "Manchester United", "De Gea is known for his quick reflexes and shot-stopping ability."),
    ("Ederson", "Brazil", "Goalkeeper", "31", "Manchester City", "Ederson is known for his distribution and composure under pressure."),
    ("James Rodriguez", "Colombia", "Attacking Midfielder", "10", "Real Madrid", "Rodriguez is known for his vision, passing, and incredible performances at the 2014 World Cup."),
    ("Gareth Bale", "Wales", "Winger", "11", "Real Madrid", "Bale is known for his pace, strength, and ability to score key goals for club and country."),
    ("Arjen Robben", "Netherlands", "Winger", "11", "Bayern Munich", "Robben is known for his cutting inside and scoring powerful goals with his left foot."),
    ("Franck Ribéry", "France", "Winger", "7", "Bayern Munich", "Ribéry was known for his pace, dribbling, and linking up with teammates at Bayern Munich."),
    ("Paul Pogba", "France", "Midfielder", "6", "Manchester United", "Pogba is known for his skill, vision, and leadership in midfield."),
    ("Sergio Agüero", "Argentina", "Forward", "10", "Manchester City", "Agüero is one of the best strikers of the Premier League, known for his goalscoring ability."),
    ("Raheem Sterling", "England", "Winger", "7", "Chelsea", "Sterling is known for his pace, dribbling, and ability to score important goals."),
    ("Jack Grealish", "England", "Winger", "10", "Manchester City", "Grealish is known for his dribbling, flair, and creativity on the ball."),
    ("Kylian Mbappé", "France", "Forward", "7", "Paris Saint-Germain", "Mbappé is one of the brightest young stars in world football, known for his speed and goalscoring ability."),
    ("Eden Hazard", "Belgium", "Winger", "10", "Real Madrid", "Hazard is known for his dribbling and creative flair, as well as his ability to break down defenses."),
    ("Toni Kroos", "Germany", "Midfielder", "8", "Real Madrid", "Kroos is known for his passing, vision, and intelligence in the midfield."),
    ("Luka Modrić", "Croatia", "Midfielder", "10", "Real Madrid", "Modrić won the Ballon d'Or in 2018 and is known for his creativity and control in midfield."),
    ("Blaise Matuidi", "France", "Midfielder", "14", "Juventus", "Matuidi is known for his work rate, tackling, and ability to box-to-box."),
    ("N'Golo Kanté", "France", "Midfielder", "7", "Chelsea", "Kanté is known for his incredible work rate, tackling, and ball recovery."),
    ("Antonio Rudiger", "Germany", "Defender", "2", "Chelsea", "Rudiger is known for his defensive strength, aggression, and leadership."),
    ("Raphaël Varane", "France", "Defender", "5", "Manchester United", "Varane is known for his speed, composure, and defensive partnerships."),
    ("Leon Goretzka", "Germany", "Midfielder", "8", "Bayern Munich", "Goretzka is known for his box-to-box ability and physicality."),
    ("Kai Havertz", "Germany", "Attacking Midfielder", "29", "Chelsea", "Havertz is known for his versatility, vision, and skill."),
    ("Marcus Rashford", "England", "Forward", "10", "Manchester United", "Rashford is known for his pace, dribbling, and clinical finishing."),
    ("Jadon Sancho", "England", "Winger", "25", "Manchester United", "Sancho is known for his dribbling, vision, and creative playmaking."),
    ("Phil Foden", "England", "Midfielder", "47", "Manchester City", "Foden is known for his dribbling, vision, and playmaking in midfield."),
    ("Jack Butland", "England", "Goalkeeper", "1", "Crystal Palace", "Butland is known for his shot-stopping ability and leadership."),
    ("Chris Smalling", "England", "Defender", "12", "AS Roma", "Smalling is known for his defensive capabilities and aerial strength."),
    ("Matteo Guendouzi", "France", "Midfielder", "29", "Marseille", "Guendouzi is known for his energy, passing, and work rate in midfield."),
    ("Bernd Leno", "Germany", "Goalkeeper", "1", "Arsenal", "Leno is known for his reflexes and consistency in goalkeeping."),
    ("Zack Steffen", "USA", "Goalkeeper", "13", "Manchester City", "Steffen is known for his shot-stopping and composure on the ball."),
    ("Kepa Arrizabalaga", "Spain", "Goalkeeper", "1", "Chelsea", "Kepa is known for his agility, reflexes, and distribution."),
    ("Iker Casillas", "Spain", "Goalkeeper", "1", "Real Madrid", "Casillas is one of the greatest goalkeepers in history, with numerous clean sheets."),
    ("Michael Owen", "England", "Forward", "10", "Liverpool", "Owen was known for his pace, finishing, and being a clinical striker."),
    ("Gareth Southgate", "England", "Defender", "6", "Aston Villa", "Southgate is now known as England's manager, but he had a successful playing career as a defender."),
    ("Mark Hughes", "Wales", "Forward", "10", "Manchester United", "Hughes was known for his leadership, work rate, and goalscoring ability."),
    ("Gary Neville", "England", "Defender", "2", "Manchester United", "Neville was one of the best right-backs in Premier League history."),
    ("Juan Mata", "Spain", "Attacking Midfielder", "8", "Manchester United", "Mata is known for his vision, passing, and ability to unlock defenses."),
    ("Javier Hernández", "Mexico", "Forward", "14", "Manchester United", "Hernández is known for his goalscoring instincts and ability to score poacher's goals."),
    ("Gonzalo Higuaín", "Argentina", "Forward", "9", "Juventus", "Higuaín is known for his clinical finishing and ability to score in crucial moments."),
    ("Mauro Icardi", "Argentina", "Forward", "9", "Paris Saint-Germain", "Icardi is known for his ability to score goals in the box and his finishing prowess."),
    ("Lucas Moura", "Brazil", "Winger", "27", "Tottenham Hotspur", "Moura is known for his pace, dribbling, and performances in big games."),
    ("Henrikh Mkhitaryan", "Armenia", "Attacking Midfielder", "10", "AS Roma", "Mkhitaryan is known for his creativity, passing, and work rate."),
    ("Mohamed Salah", "Egypt", "Winger", "11", "Liverpool", "Salah is known for his pace, dribbling, and goalscoring ability."),
    ("Timo Werner", "Germany", "Forward", "11", "Chelsea", "Werner is known for his pace and goalscoring ability."),
    ("Eduardo Camavinga", "France", "Midfielder", "25", "Real Madrid", "Camavinga is known for his composure, dribbling, and ability to control midfield."),
    ("Vinicius Jr.", "Brazil", "Winger", "20", "Real Madrid", "Vinicius Jr. is known for his pace, dribbling, and ability to take on defenders."),
    ("Ruben Dias", "Portugal", "Defender", "3", "Manchester City", "Dias is known for his leadership, tackling, and composure at the back."),
    ("João Cancelo", "Portugal", "Defender", "27", "Manchester City", "Cancelo is known for his versatility, dribbling, and ability to get forward from defense."),
    ("Raul Jiménez", "Mexico", "Forward", "9", "Wolverhampton Wanderers", "Jiménez is known for his aerial ability, hold-up play, and finishing."),
    ("Jules Koundé", "France", "Defender", "23", "Barcelona", "Koundé is known for his defensive skills, pace, and ability to read the game."),
]

# Function to get a random player from the list
def get_random_player():
    return random.choice(players)

# Start the game
def start_game():
    score = 0
    print("Welcome to the Football Player Guessing Game!")
    print("Try to guess the football player based on the clues provided.")
    print("You will have 30 seconds to answer each question.")
    
    while True:
        player, nation, position, jersey, club, bio = get_random_player()
        
        print("\nClue 1: Nation - " + nation)
        print("Clue 2: Position - " + position)
        print("Clue 3: Jersey Number - " + jersey)
        print("Clue 4: Iconic Club - " + club)
        
        # Start the timer
        start_time = time.time()
        
        guess = input("\nWho is this player? (You have 30 seconds): ").strip()
        
        # Stop the timer
        time_taken = time.time() - start_time
        
        if time_taken > 30:
            print("Time's up! You took too long.")
            print(f"Correct answer was {player}.")
            print(f"Bio: {bio}")
        elif guess.lower() == player.lower():
            print("Correct! Well done.")
            print(f"Bio: {bio}")
            score += 1
        else:
            print(f"Wrong! The correct answer was {player}.")
            print(f"Bio: {bio}")
        
        print(f"Time taken: {round(time_taken, 2)} seconds")
        
        play_again = input("\nDo you want to keep playing? (yes/no): ").strip().lower()
        if play_again != 'yes':
            print(f"Game over! Your final score: {score}")
            break

# Run the game
start_game()
