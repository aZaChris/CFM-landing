import { PHONE, SOCIAL } from '../data.js';
import ExternalLink from './ExternalLink.jsx';

export default function Footer() {
  return (
    <footer className="site-footer">
      <div className="container footer-inner">
        <p className="footer-brand">
          <span className="brand-mark">CFM</span> Centro di Formazione Musicale
        </p>
        <p>
          Via Montepellegrino, 151 · 90142 Palermo (PA)
          <br />
          <a href={PHONE.href}>{PHONE.display}</a>
        </p>
        <p>
          {SOCIAL.map((s, i) => (
            <span key={s.href}>
              {i > 0 && ' · '}
              <ExternalLink href={s.href}>{s.label}</ExternalLink>
            </span>
          ))}
        </p>
        <p className="small">© 2026 CFM Centro di Formazione Musicale. Foto: archivio CFM.</p>
      </div>
    </footer>
  );
}
