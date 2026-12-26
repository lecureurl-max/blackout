import SwiftUI
import Capacitor

public struct CapacitorView: UIViewControllerRepresentable {
    public func makeUIViewController(context: Context) -> CAPBridgeViewController {
        BlackoutViewController()
    }

    public func updateUIViewController(_ vc: CAPBridgeViewController, context: Context) {}
}

/// Depuis iOS 26, le système floute les bords des zones qui défilent : sous l'heure, les titres
/// et les pièces paraissaient flous et comme mordus. L'appli dessine déjà son haut de page,
/// on coupe donc cet effet partout, y compris dans les pages des jeux.
class BlackoutViewController: CAPBridgeViewController {
    private var veille: Timer?

    override func viewDidAppear(_ animated: Bool) {
        super.viewDidAppear(animated)
        sansFlou()
        // les pages des jeux créent leurs propres zones défilantes en cours de route
        veille?.invalidate()
        veille = Timer.scheduledTimer(timeInterval: 0.5, target: self, selector: #selector(sansFlou), userInfo: nil, repeats: true)
    }

    override func viewDidDisappear(_ animated: Bool) {
        super.viewDidDisappear(animated)
        veille?.invalidate()
        veille = nil
    }

    @objc private func sansFlou() {
        #if compiler(>=6.2)
        if #available(iOS 26.0, *), let racine = webView {
            couper(racine)
        }
        #endif
    }

    #if compiler(>=6.2)
    @available(iOS 26.0, *)
    private func couper(_ vue: UIView) {
        if let zone = vue as? UIScrollView {
            for effet in [zone.topEdgeEffect, zone.leftEdgeEffect, zone.bottomEdgeEffect, zone.rightEdgeEffect] where !effet.isHidden {
                effet.isHidden = true
            }
        }
        for enfant in vue.subviews {
            couper(enfant)
        }
    }
    #endif
}
