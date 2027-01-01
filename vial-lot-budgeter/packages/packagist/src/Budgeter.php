<?php
declare(strict_types=1);
namespace PeptidosColombia\VialLotBudgeter;

final class Budgeter
{
    public static function discountRate(int $vialCount): float
    {
        if ($vialCount < 1) throw new \InvalidArgumentException('vialCount must be >= 1');
        return $vialCount >= 10 ? 0.20 : ($vialCount >= 5 ? 0.15 : 0.0);
    }
    public static function calculate(int $vialCount, float $unitPrice, float $mgPerVial): array
    {
        if ($unitPrice <= 0 || $mgPerVial <= 0) throw new \InvalidArgumentException('unitPrice and mgPerVial must be positive');
        $rate = self::discountRate($vialCount);
        $listTotal = $vialCount * $unitPrice;
        $savings = $listTotal * $rate;
        $netTotal = $listTotal - $savings;
        $totalMg = $vialCount * $mgPerVial;
        return [
            'vial_count' => $vialCount,
            'discount_pct' => (int) round($rate * 100),
            'list_total' => round($listTotal, 2),
            'savings' => round($savings, 2),
            'net_total' => round($netTotal, 2),
            'effective_unit_price' => round($netTotal / $vialCount, 2),
            'total_mg' => round($totalMg, 3),
            'cost_per_mg' => round($netTotal / $totalMg, 2),
        ];
    }
}
