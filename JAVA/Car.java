public class Car {
    // Fields
    private String color;
    private int speed;
    private int mileage;

    // Constructor
    public Car(String color, int speed, int mileage) {
        this.color = color;
        this.speed = speed;
        this.mileage = mileage;
    }

    // Methods
    public void accelerate() {
        speed += 10;
    }

    public void brake() {
        speed -= 10;
    }

    public void drive(int distance) {
        mileage += distance;
    }

    public String getColor() {
        return color;
    }

    public int getSpeed() {
        return speed;
    }

    public int getMileage() {
        return mileage;
    }

    public void displayDetails() {
        System.out.println("Car Color: " + color);
        System.out.println("Current Speed: " + speed);
        System.out.println("Total Mileage: " + mileage);
    }
}

