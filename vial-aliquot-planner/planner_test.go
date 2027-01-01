package vialaliquot

import "testing"

func TestCalculateStock(t *testing.T) {
	res, err := CalculateStock(10.0, 2.0)
	if err != nil || res.ConcentrationMg != 5.0 || res.ConcentrationUg != 5000.0 {
		t.Fatalf("unexpected stock: %+v err=%v", res, err)
	}
}

func TestPlanAliquots(t *testing.T) {
	plan, err := PlanAliquots(10.0, 2.0, 100.0, 50.0)
	if err != nil || plan.AliquotCount != 19 || plan.MassPerTubeUg != 500.0 {
		t.Fatalf("unexpected plan: %+v err=%v", plan, err)
	}
}

func TestSerialDilution(t *testing.T) {
	steps, err := SerialDilution(5000.0, 10.0, 1000.0, 3)
	if err != nil || len(steps) != 3 || steps[2].ConcentrationUg != 5.0 {
		t.Fatalf("unexpected serial: %+v err=%v", steps, err)
	}
}
