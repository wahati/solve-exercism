using System.Reflection.Metadata.Ecma335;

class BirdCount
{
    private int[] birdsPerDay;

    public BirdCount(int[] birdsPerDay)
    {
        this.birdsPerDay = birdsPerDay;
    }

    public static int[] LastWeek()
    {
        return [0, 2, 5, 3, 7, 8, 4];
    }

    public int Today()
    {
        return birdsPerDay[^1];
    }

    public void IncrementTodaysCount()
    {
        birdsPerDay[^1]++;
    }

    public bool HasDayWithoutBirds()
    {
        return Array.Exists(birdsPerDay, x => x == 0);
    }

    public int CountForFirstDays(int numberOfDays)
    {
        int sumOfBirds = 0;
        for (int i = 0; i < numberOfDays; i++)
        {
            sumOfBirds += birdsPerDay[i];
        }
        return sumOfBirds;
    }

    public int BusyDays()
    {
        return birdsPerDay.Count(x => x >= 5);
    }
}
