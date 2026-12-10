import SwiftUI

/// Colours by unit so the three practice sets stay easy to tell apart.
enum Theme {
    static func tint(for tag: String?) -> Color {
        switch tag {
        case "Ex 1": return Color(red: 0.25, green: 0.56, blue: 1.0)               // first-order: blue
        case "Ex 2": return Color(red: 0.2, green: 0.8, blue: 0.75)                // higher-order, qualitative: teal
        case "Ex 3": return Color(red: 0.69, green: 0.45, blue: 1.0)               // UC, systems: purple
        case "Mistakes": return Color(red: 1.0, green: 0.38, blue: 0.38)           // red
        case "Drill", "Practice": return Color(red: 1.0, green: 0.8, blue: 0.25)   // yellow
        case "Final", "Plan": return Color(red: 0.3, green: 0.82, blue: 0.45)      // green
        case "Formulas": return Color(red: 1.0, green: 0.62, blue: 0.2)            // orange
        case "Apps": return Color(red: 0.6, green: 0.65, blue: 0.75)               // grey-blue
        default: return Color(red: 0.25, green: 0.56, blue: 1.0)
        }
    }
}
