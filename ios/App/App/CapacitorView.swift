import SwiftUI
import Capacitor
import WebKit

public struct CapacitorView: UIViewControllerRepresentable {
    public func makeUIViewController(context: Context) -> CAPBridgeViewController {
        BlackoutViewController()
    }

    public func updateUIViewController(_ vc: CAPBridgeViewController, context: Context) {}
}

/// Depuis iOS 26, le système floute les bords des zones qui défilent : sous l'heure, les titres
/// et les pièces paraissaient flous et comme mordus. L'appli dessine déjà son haut de page,
/// on coupe donc cet effet partout, y compris dans les pages des jeux.
class BlackoutViewController: CAPBridgeViewController, WKScriptMessageHandler {
    private var veille: Timer?

    override func capacitorDidLoad() {
        // le jeu prévient quand une partie ou un salon est ouvert : l'iPhone ne se met alors pas en veille
        webView?.configuration.userContentController.add(self, name: "ecran")
        // … et quand il faut vibrer : Safari ne sait pas le faire, l'appli s'en charge
        webView?.configuration.userContentController.add(self, name: "vibre")
    }

    func userContentController(_ userContentController: WKUserContentController, didReceive message: WKScriptMessage) {
        if message.name == "vibre" {
            vibrer(message.body as? String ?? "")
        } else {
            UIApplication.shared.isIdleTimerDisabled = (message.body as? Bool) ?? false
        }
    }

    private lazy var chocLeger = UIImpactFeedbackGenerator(style: .light)
    private lazy var chocMoyen = UIImpactFeedbackGenerator(style: .medium)
    private lazy var chocFort = UIImpactFeedbackGenerator(style: .heavy)
    private lazy var signal = UINotificationFeedbackGenerator()

    private func vibrer(_ genre: String) {
        switch genre {
        case "leger": chocLeger.impactOccurred()
        case "moyen": chocMoyen.impactOccurred()
        case "fort": chocFort.impactOccurred()
        case "succes": signal.notificationOccurred(.success)
        case "alerte": signal.notificationOccurred(.warning)
        case "erreur": signal.notificationOccurred(.error)
        default: break
        }
    }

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
