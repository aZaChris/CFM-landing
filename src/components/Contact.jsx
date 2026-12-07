import { MAPS_URL, PHONE, SOCIAL } from '../data.js';
import ExternalLink from './ExternalLink.jsx';
import Reveal from './Reveal.jsx';

export default function Contact() {
  return (
    <section className="section" id="contatti" aria-labelledby="contatti-titolo">
      <div className="container contact-grid">
        <Reveal>
          <p className="eyebrow">Contatti</p>
          <h2 id="contatti-titolo">Passa a trovarci o chiamaci</h2>
          <dl className="contact-list">
            <div>
              <dt>Indirizzo</dt>
              <dd>
                Via Montepellegrino, 151
                <br />
                90142 Palermo (PA)
              </dd>
            </div>
            <div>
              <dt>Telefono</dt>
              <dd>
                <a href={PHONE.href}>{PHONE.display}</a>
              </dd>
            </div>
            <div>
              <dt>Orari</dt>
              <dd>Da confermare</dd>
            </div>
            <div>
              <dt>Social</dt>
              <dd>
                {SOCIAL.map((s, i) => (
                  <span key={s.href}>
                    {i > 0 && ' · '}
                    <ExternalLink href={s.href}>{s.label}</ExternalLink>
                  </span>
                ))}
              </dd>
            </div>
          </dl>
          <div className="cta-group">
            <a className="btn btn-primary" href={PHONE.href}>
              Chiama {PHONE.display}
            </a>
            <ExternalLink className="btn btn-outline" href={MAPS_URL}>
              Ottieni indicazioni
            </ExternalLink>
          </div>
        </Reveal>

        <Reveal as="figure" className="contact-media" delay={150}>
          <div className="tile-frame">
            <img
              src="/assets/img/reception.jpg"
              width="576"
              height="576"
              loading="lazy"
              alt="L'ingresso del CFM con il logo a forma di chitarra sulla parete rossa."
            />
          </div>
        </Reveal>
      </div>
    </section>
  );
}
