public class Main {
    public static void main(String[] args) {
        // Create two objects from the Car class
        Car myRedCar = new Car("Red", 60, 0);
        Car myBlueCar = new Car("Blue", 80, 0);

        // Display initial details
        System.out.println("Initial Details:");
        myRedCar.displayDetails();
        myBlueCar.displayDetails();

        // Perform actions
        myRedCar.accelerate();
        myRedCar.drive(100);
        myBlueCar.brake();
        myBlueCar.drive(50);

        // Display updated details
        System.out.println("\nUpdated Details:");
        myRedCar.displayDetails();
        myBlueCar.displayDetails();
    }
}

