import SwiftUI

/// Colours by area of MATH 2650 Exam 3 so each kind of problem is recognisable at a glance.
enum Theme {
    static func tint(for tag: String?) -> Color {
        switch tag {
        case "Mod A", "Mod B": return Color(red: 0.25, green: 0.56, blue: 1.0)      // scalar equations: blue
        case "Mod C", "Mod D": return Color(red: 0.2, green: 0.8, blue: 0.75)       // conversion, elimination: teal
        case "Mod E", "Mod F", "Mod G": return Color(red: 0.69, green: 0.45, blue: 1.0) // eigenvalue systems: purple
        case "Mistakes": return Color(red: 1.0, green: 0.38, blue: 0.38)            // red
        case "Plan": return Color(red: 1.0, green: 0.8, blue: 0.25)                 // yellow
        case "Exam", "Review": return Color(red: 0.3, green: 0.82, blue: 0.45)      // green
        case "Tricks", "Prereq": return Color(red: 1.0, green: 0.62, blue: 0.2)     // orange
        default: return Color(red: 0.25, green: 0.56, blue: 1.0)
        }
    }
}
