//! A record of finished loans.

pub struct Loan {
    pub tool: String,
    pub member: String,
    pub fee_cents: u32,
}

#[derive(Debug, PartialEq)]
pub struct Archived {
    pub tool: String,
    pub fee_cents: u32,
}

// @spec ARCH-001, ARCH-002
pub fn archive(loan: &Loan) -> Archived {
    Archived { tool: loan.tool.clone(), fee_cents: loan.fee_cents }
}

#[cfg(test)]
mod tests {
    use super::*;

    // @spec ARCH-001
    #[test]
    fn keeps_the_tool_and_the_fee() {
        let loan = Loan { tool: "ladder".into(), member: "Ines".into(), fee_cents: 150 };
        assert_eq!(archive(&loan), Archived { tool: "ladder".into(), fee_cents: 150 });
    }

    // @spec ARCH-002
    #[test]
    fn every_field_is_kept_or_dropped() {
        // Kept: tool, fee_cents. Dropped: member.
        let Loan { tool: _, fee_cents: _, member: _ } =
            Loan { tool: String::new(), member: String::new(), fee_cents: 0 };
    }
}
