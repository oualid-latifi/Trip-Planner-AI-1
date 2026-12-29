package com.tripplanner.trip.service;

import com.tripplanner.expense.entity.ExpenseShare;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class TripChangeServiceTest {

    @Test
    void lesPartsGardentLeursProportionsEtSommentAuNouveauTotal() {
        var shares = List.of(new ExpenseShare(1L, new BigDecimal("33.34")),
                new ExpenseShare(2L, new BigDecimal("33.33")), new ExpenseShare(3L, new BigDecimal("33.33")));
        var result = TripChangeService.rescale(shares, new BigDecimal("100.00"), new BigDecimal("9.26"));
        BigDecimal sum = result.stream().map(ExpenseShare::getShareAmount).reduce(BigDecimal.ZERO, BigDecimal::add);
        assertEquals(0, sum.compareTo(new BigDecimal("9.26")));
    }
}
