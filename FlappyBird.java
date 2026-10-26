import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.awt.event.KeyEvent;
import java.awt.event.KeyListener;
import java.util.ArrayList;
import java.util.Random;

/**
 * Main class for the Flappy Bird game.
 * Sets up the JFrame window.
 */
public class FlappyBird extends JFrame {

    // Game panel instance
    private GamePanel gamePanel;

    /**
     * Constructor for FlappyBird.
     * Initializes the JFrame.
     */
    public FlappyBird() {
        setTitle("Flappy Bird");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setResizable(false); // Prevent resizing

        gamePanel = new GamePanel();
        add(gamePanel); // Add the game panel to the frame

        pack(); // Adjusts frame size to fit the preferred size of its subcomponents
        setLocationRelativeTo(null); // Center the window on the screen
        setVisible(true); // Make the window visible

        // Start the game loop in the panel after the frame is visible
        gamePanel.startGame();
    }

    /**
     * Main method to start the application.
     *
     * @param args Command line arguments (not used).
     */
    public static void main(String[] args) {
        // Ensure GUI updates are done on the Event Dispatch Thread
        SwingUtilities.invokeLater(() -> new FlappyBird());
    }
}

/**
 * GamePanel class handles the game logic and drawing.
 */
class GamePanel extends JPanel implements ActionListener, KeyListener {

    // --- Constants ---
    private static final int PANEL_WIDTH = 360;
    private static final int PANEL_HEIGHT = 640;
    private static final int BIRD_WIDTH = 34;
    private static final int BIRD_HEIGHT = 24;
    private static final int PIPE_WIDTH = 64;
    private static final int PIPE_HEIGHT = 512; // Total height of the pipe image (top + bottom)
    private static final int PIPE_GAP = 150;    // Vertical gap between top and bottom pipes

    // --- Game State ---
    private boolean gameOver = false;
    private boolean gameStarted = false;
    private int score = 0;

    // --- Bird Properties ---
    private int birdX = PANEL_WIDTH / 8;
    private int birdY = PANEL_HEIGHT / 2 - BIRD_HEIGHT / 2;
    private int birdVelocityY = 0;
    private final int GRAVITY = 1;
    private final int FLAP_STRENGTH = -9; // Negative value for upward movement

    // --- Pipe Properties ---
    private ArrayList<Rectangle> pipes; // Stores rectangles representing pipes
    private final int PIPE_SPAWN_DELAY = 100; // Controls how often pipes spawn (lower is faster)
    private int pipeSpawnTimer = 0;
    private final int PIPE_VELOCITY_X = -3; // Speed at which pipes move left
    private Random random;

    // --- Game Loop Timer ---
    private Timer gameLoopTimer;

    /**
     * Constructor for GamePanel.
     * Sets up panel properties, listeners, and initializes game elements.
     */
    public GamePanel() {
        setPreferredSize(new Dimension(PANEL_WIDTH, PANEL_HEIGHT));
        setBackground(Color.CYAN); // Set background color
        setFocusable(true);       // Allow panel to receive keyboard focus
        addKeyListener(this);     // Add key listener to this panel

        pipes = new ArrayList<>();
        random = new Random();

        // Initialize and start the game loop timer
        gameLoopTimer = new Timer(1000 / 60, this); // ~60 FPS
    }

    /**
     * Starts the game loop timer. Called after the JFrame is visible.
     */
    public void startGame() {
        gameLoopTimer.start();
    }

    /**
     * Resets the game state to the initial values.
     */
    private void resetGame() {
        birdY = PANEL_HEIGHT / 2 - BIRD_HEIGHT / 2;
        birdVelocityY = 0;
        pipes.clear();
        score = 0;
        gameOver = false;
        gameStarted = false;
        pipeSpawnTimer = 0; // Reset pipe spawn timer
        gameLoopTimer.start(); // Restart the timer if stopped
    }

    /**
     * Spawns a new pair of pipes (top and bottom).
     */
    private void spawnPipe() {
        // Calculate the Y position for the top pipe's bottom edge
        // Ensure there's enough space for the gap and some variation
        int topPipeBottomY = PIPE_GAP / 2 + random.nextInt(PANEL_HEIGHT - PIPE_GAP - 100) + 50; // Added offset for variability

        // Top pipe rectangle (starts off-screen to the right)
        Rectangle topPipe = new Rectangle(PANEL_WIDTH, 0, PIPE_WIDTH, topPipeBottomY);
        pipes.add(topPipe);

        // Bottom pipe rectangle (starts off-screen to the right)
        int bottomPipeTopY = topPipeBottomY + PIPE_GAP;
        Rectangle bottomPipe = new Rectangle(PANEL_WIDTH, bottomPipeTopY, PIPE_WIDTH, PANEL_HEIGHT - bottomPipeTopY);
        pipes.add(bottomPipe);
    }

    /**
     * Moves the bird based on gravity and flapping.
     */
    private void moveBird() {
        birdVelocityY += GRAVITY;
        birdY += birdVelocityY;

        // Prevent bird from going off the top of the screen
        if (birdY < 0) {
            birdY = 0;
            birdVelocityY = 0; // Stop upward momentum if hitting the top
        }

        // Check for collision with the ground
        if (birdY + BIRD_HEIGHT > PANEL_HEIGHT) {
            birdY = PANEL_HEIGHT - BIRD_HEIGHT; // Keep bird on the ground
            birdVelocityY = 0;
            gameOver = true;
        }
    }

    /**
     * Moves the pipes to the left.
     * Removes pipes that have moved off-screen.
     * Checks for scoring.
     */
    private void movePipes() {
        boolean passedPipe = false; // Flag to check if bird passed a pipe in this frame

        for (int i = pipes.size() - 1; i >= 0; i--) {
            Rectangle pipe = pipes.get(i);
            pipe.x += PIPE_VELOCITY_X;

            // Check for scoring (bird passes the center of the pipe pair)
            // We only check the top pipe's position for scoring logic simplicity
            if (i % 2 == 0) { // Check only top pipes for scoring logic
                 // Check if the bird's front edge just passed the pipe's center
                if (birdX > pipe.x + PIPE_WIDTH / 2 && birdX + PIPE_VELOCITY_X <= pipe.x + PIPE_WIDTH / 2) {
                    if (!gameOver) { // Only score if the game is not over
                       score++;
                       passedPipe = true; // Indicate a pipe was passed
                    }
                }
            }


            // Remove pipes that are off-screen to the left
            if (pipe.x + PIPE_WIDTH < 0) {
                pipes.remove(i);
                // Important: Adjust index if removing from the middle during iteration
                // Since we iterate backwards, this is handled correctly.
            }
        }
         // Optional: Play a sound effect when scoring
         // if (passedPipe) { /* Play sound */ }
    }

    /**
     * Checks for collisions between the bird and the pipes.
     */
    private void checkCollisions() {
        Rectangle birdBounds = new Rectangle(birdX, birdY, BIRD_WIDTH, BIRD_HEIGHT);

        for (Rectangle pipe : pipes) {
            if (birdBounds.intersects(pipe)) {
                gameOver = true;
                break; // No need to check further pipes
            }
        }
    }

    /**
     * Called by the Timer in the game loop.
     * Updates the game state.
     *
     * @param e ActionEvent object (not used).
     */
    @Override
    public void actionPerformed(ActionEvent e) {
        if (gameStarted && !gameOver) {
            moveBird();
            movePipes();
            checkCollisions();

            // Spawn new pipes periodically
            pipeSpawnTimer++;
            if (pipeSpawnTimer > PIPE_SPAWN_DELAY) {
                spawnPipe();
                pipeSpawnTimer = 0;
            }
        } else if (gameOver) {
            // Stop the timer when the game is over
            gameLoopTimer.stop();
        }

        repaint(); // Request the panel to be redrawn
    }

    /**
     * Paints the game components onto the panel.
     *
     * @param g Graphics object used for drawing.
     */
    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g); // Clears the panel with the background color

        Graphics2D g2d = (Graphics2D) g; // Use Graphics2D for more features if needed

        // --- Draw Pipes ---
        g.setColor(Color.GREEN.darker()); // Dark green for pipes
        for (Rectangle pipe : pipes) {
            g.fillRect(pipe.x, pipe.y, pipe.width, pipe.height);
            // Add outline for better visibility
            g.setColor(Color.BLACK);
            g.drawRect(pipe.x, pipe.y, pipe.width, pipe.height);
            g.setColor(Color.GREEN.darker()); // Reset color
        }


        // --- Draw Bird ---
        g.setColor(Color.YELLOW);
        g.fillRect(birdX, birdY, BIRD_WIDTH, BIRD_HEIGHT);
        // Add outline for better visibility
        g.setColor(Color.BLACK);
        g.drawRect(birdX, birdY, BIRD_WIDTH, BIRD_HEIGHT);


        // --- Draw Score ---
        g.setColor(Color.WHITE);
        g.setFont(new Font("Arial", Font.BOLD, 36));
        String scoreText = String.valueOf(score);
        int scoreWidth = g.getFontMetrics().stringWidth(scoreText);
        g.drawString(scoreText, PANEL_WIDTH / 2 - scoreWidth / 2, 70);

        // --- Draw Start/Game Over Messages ---
        if (!gameStarted) {
            g.setColor(Color.WHITE);
            g.setFont(new Font("Arial", Font.BOLD, 24));
            String startMsg = "Press SPACE to Start";
            int msgWidth = g.getFontMetrics().stringWidth(startMsg);
            g.drawString(startMsg, PANEL_WIDTH / 2 - msgWidth / 2, PANEL_HEIGHT / 2 - 50);
        } else if (gameOver) {
            g.setColor(Color.RED);
            g.setFont(new Font("Arial", Font.BOLD, 36));
            String gameOverMsg = "Game Over!";
            int msgWidth = g.getFontMetrics().stringWidth(gameOverMsg);
            g.drawString(gameOverMsg, PANEL_WIDTH / 2 - msgWidth / 2, PANEL_HEIGHT / 2 - 50);

            g.setColor(Color.WHITE);
            g.setFont(new Font("Arial", Font.PLAIN, 20));
            String restartMsg = "Press SPACE to Restart";
            msgWidth = g.getFontMetrics().stringWidth(restartMsg);
            g.drawString(restartMsg, PANEL_WIDTH / 2 - msgWidth / 2, PANEL_HEIGHT / 2);
        }
    }

    // --- KeyListener Methods ---

    @Override
    public void keyTyped(KeyEvent e) {
        // Not used
    }

    @Override
    public void keyPressed(KeyEvent e) {
        if (e.getKeyCode() == KeyEvent.VK_SPACE) {
            if (!gameStarted) {
                gameStarted = true; // Start the game on the first flap
                // Optionally spawn the first pipe immediately
                // spawnPipe();
            }

            if (!gameOver) {
                birdVelocityY = FLAP_STRENGTH; // Apply upward velocity (flap)
            } else {
                // If game is over, space restarts the game
                resetGame();
            }
        }
    }

    @Override
    public void keyReleased(KeyEvent e) {
        // Not used
    }
}
