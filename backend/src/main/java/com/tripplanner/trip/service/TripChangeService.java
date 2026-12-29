package com.tripplanner.trip.service;

import com.tripplanner.common.enums.Currency;
import com.tripplanner.currency.service.CurrencyService;
import com.tripplanner.expense.entity.Expense;
import com.tripplanner.expense.entity.ExpenseShare;
import com.tripplanner.expense.repository.ExpenseRepository;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.ArrayList;
import java.util.List;

/** Répercute sur l'itinéraire et les dépenses un changement de dates ou de devise d'un voyage. */
@Service
@Transactional
public class TripChangeService {

    private final JdbcTemplate jdbc;
    private final ExpenseRepository expenses;
    private final CurrencyService currencies;

    public TripChangeService(JdbcTemplate jdbc, ExpenseRepository expenses, CurrencyService currencies) {
        this.jdbc = jdbc;
        this.expenses = expenses;
        this.currencies = currencies;
    }

    /** Les journées suivent la nouvelle date de départ ; les rappels sont réarmés. */
    public void departureMoved(Long tripId, LocalDate from, LocalDate to) {
        if (from == null || to == null || from.equals(to)) return;
        int delta = Math.toIntExact(ChronoUnit.DAYS.between(from, to));
        jdbc.update("update itinerary_days set day_date = day_date + cast(? as integer), updated_at = now(), "
                + "version = version + 1 where trip_id = ? and day_date is not null", delta, tripId);
        jdbc.update("update activities set reminder_sent = false where trip_id = ?", tripId);
    }

    /** Recalcule les montants exprimés dans la devise du voyage. */
    public void currencyChanged(Long tripId, Currency from, Currency to) {
        if (from == to) return;
        for (Expense e : expenses.findByTripIdOrderByExpenseDateDescIdDesc(tripId)) {
            BigDecimal before = e.getAmountInTripCurrency();
            BigDecimal after = currencies.convert(e.getAmount(), e.getCurrency(), to);
            e.setAmountInTripCurrency(after);
            e.replaceShares(rescale(e.getShares().stream().toList(), before, after));
        }
        jdbc.query("select id, estimated_cost from activities where trip_id = ? and estimated_cost is not null",
                        (rs, i) -> new Object[]{currencies.convert(rs.getBigDecimal(2), from, to), rs.getLong(1)}, tripId)
                .forEach(row -> jdbc.update("update activities set estimated_cost = ?, updated_at = now(), "
                        + "version = version + 1 where id = ?", row));
    }

    /** Répartit le nouveau total dans les mêmes proportions ; le dernier absorbe l'arrondi. */
    static List<ExpenseShare> rescale(List<ExpenseShare> shares, BigDecimal before, BigDecimal after) {
        List<ExpenseShare> result = new ArrayList<>();
        BigDecimal left = after;
        for (int i = 0; i < shares.size(); i++) {
            BigDecimal amount = i == shares.size() - 1 || before.signum() == 0 ? left
                    : shares.get(i).getShareAmount().multiply(after).divide(before, 2, RoundingMode.DOWN);
            left = left.subtract(amount);
            result.add(new ExpenseShare(shares.get(i).getUserId(), amount));
        }
        return result;
    }
}
