// Package vialaliquot provides offline laboratory calculations for lyophilized
// reagent reconstitution, micro-aliquot splitting, and serial dilution planning.
//
// For laboratory research use only. Not medical advice.
package vialaliquot

import (
	"errors"
	"math"
)

// StockResult holds the calculated stock concentration for a reconstituted vial.
type StockResult struct {
	MassMg          float64
	DiluentMl       float64
	ConcentrationMg float64
	ConcentrationUg float64
}

// AliquotPlan describes how a reconstituted stock volume splits into equal aliquots.
type AliquotPlan struct {
	AliquotCount    int
	AliquotVolumeUl float64
	MassPerTubeUg   float64
	UsableVolumeUl  float64
	DeadVolumeUl    float64
	ResidualUl      float64
}

// DilutionStep represents a single step in a serial dilution series.
type DilutionStep struct {
	Step             int
	CumulativeFactor float64
	TransferUl       float64
	DiluentUl        float64
	ConcentrationUg  float64
}

func round4(v float64) float64 {
	return math.Round(v*10000) / 10000
}

// CalculateStock computes stock concentration in mg/mL and ug/mL.
func CalculateStock(massMg, diluentMl float64) (StockResult, error) {
	if massMg <= 0 || diluentMl <= 0 {
		return StockResult{}, errors.New("massMg and diluentMl must be positive")
	}
	mgPerMl := massMg / diluentMl
	return StockResult{
		MassMg:          round4(massMg),
		DiluentMl:       round4(diluentMl),
		ConcentrationMg: round4(mgPerMl),
		ConcentrationUg: round4(mgPerMl * 1000.0),
	}, nil
}

// PlanAliquots splits a reconstituted stock into equal micro-aliquots with dead-volume reserve.
func PlanAliquots(massMg, diluentMl, aliquotVolumeUl, deadVolumeUl float64) (AliquotPlan, error) {
	stock, err := CalculateStock(massMg, diluentMl)
	if err != nil {
		return AliquotPlan{}, err
	}
	if aliquotVolumeUl <= 0 || deadVolumeUl < 0 {
		return AliquotPlan{}, errors.New("aliquotVolumeUl must be > 0 and deadVolumeUl >= 0")
	}
	totalUl := diluentMl * 1000.0
	usableUl := totalUl - deadVolumeUl
	if usableUl < aliquotVolumeUl {
		return AliquotPlan{}, errors.New("usable volume is smaller than one aliquot")
	}
	count := int(math.Floor(usableUl / aliquotVolumeUl))
	massPerTubeUg := stock.ConcentrationUg * (aliquotVolumeUl / 1000.0)
	residual := usableUl - float64(count)*aliquotVolumeUl
	return AliquotPlan{
		AliquotCount:    count,
		AliquotVolumeUl: round4(aliquotVolumeUl),
		MassPerTubeUg:   round4(massPerTubeUg),
		UsableVolumeUl:  round4(usableUl),
		DeadVolumeUl:    round4(deadVolumeUl),
		ResidualUl:      round4(residual),
	}, nil
}

// SerialDilution generates a multi-step serial dilution table.
func SerialDilution(initialUgPerMl, factor, finalVolumeUl float64, steps int) ([]DilutionStep, error) {
	if initialUgPerMl <= 0 || factor <= 1 || finalVolumeUl <= 0 || steps < 1 || steps > 24 {
		return nil, errors.New("invalid serial dilution parameters")
	}
	transferUl := finalVolumeUl / factor
	diluentUl := finalVolumeUl - transferUl
	result := make([]DilutionStep, 0, steps)
	cum := 1.0
	for i := 1; i <= steps; i++ {
		cum *= factor
		result = append(result, DilutionStep{
			Step:             i,
			CumulativeFactor: round4(cum),
			TransferUl:       round4(transferUl),
			DiluentUl:        round4(diluentUl),
			ConcentrationUg:  round4(initialUgPerMl / cum),
		})
	}
	return result, nil
}
