# Pygame Chase Game 🎮

A simple and fun Python game made with **Pygame**, where the player collects coins and diamonds while avoiding enemies. One enemy chases the player, while another chases the boost (rocket), creating exciting dynamic gameplay.

---

## 🕹️ Gameplay

- **Player:** Move using arrow keys.
- **Coins:** Give 1 point when collected.
- **Diamond:** Gives 10 points.
- **Rocket / Boost:** Increases player speed for a short time.
- **Enemies:** 
  - Enemy 1 → chases the player.
  - Enemy 2 → chases the rocket/boost.

Colliding with an enemy resets the game.

---

## 🎮 Controls

| Key         | Action             |
|------------|------------------|
| Arrow Keys | Move the player   |
| R          | Restart the game  |
| Mouse      | Click "Restart" button |

---

## 📂 File Structure

pygame-game/
│
├── main.py
├── images/
│ ├── player.png
│ ├── enemy1.png
│ ├── enemy2.png
│ ├── coin.png
│ ├── diamond.png
│ └── rocket.png
│
├── sounds/
│ ├── coin_sound.wav
│ └── scary_music.wav
│
└── README.md


---

## ⚡ Requirements

- Python 3.x  
- [Pygame](https://www.pygame.org/news)

Install Pygame with pip:

```bash
pip install pygame
🚀 How to Play
Unzip the downloaded folder (if using the zip version).

Open terminal / command prompt in the folder containing main.py.

Run the game:

python main.py
Move the player to collect coins and diamonds.

Avoid enemies and use the rocket boost to increase speed.

Restart the game with R or the Restart button.

✨ Author
Dimitris Saouridis
Have fun playing! 🎉
