import { Fragment } from 'react';
import { HERO_TITLE, MAPS_URL, PHONE, RATING } from '../data.js';
import { useParallax } from '../motion.js';
import ExternalLink from './ExternalLink.jsx';

export default function Hero() {
  const mediaRef = useParallax(0.07);
  const words = HERO_TITLE.length;

  return (
    <section className="hero" id="top" aria-labelledby="hero-titolo">
      <div className="container hero-grid">
        <div className="hero-copy">
          <p className="eyebrow intro" style={{ '--d': '0ms' }}>
            Scuola di musica · Via Montepellegrino, Palermo
          </p>

          <h1 id="hero-titolo" className="hero-title">
            {HERO_TITLE.map((w, i) => (
              <Fragment key={i}>
                <span className="word">
                  <span className="word-inner" style={{ '--d': `${120 + i * 55}ms` }}>
                    {w.em ? <em>{w.t}</em> : w.t}
                    {w.after || ''}
                  </span>
                </span>
                {i < HERO_TITLE.length - 1 ? ' ' : ''}
              </Fragment>
            ))}
          </h1>

          <blockquote className="hero-quote intro" style={{ '--d': `${200 + words * 55}ms` }}>
            <p>
              “Personale sempre disponibile e gentile. Attrezzatura nelle varie aule sofisticata e di qualità. Ottima
              sala prove con ambiente climatizzato e strumentazione veramente super!”
            </p>
            <footer>
              <span className="stars" aria-hidden="true">★★★★★</span> Giuseppe Madonia, Local Guide su Google
            </footer>
          </blockquote>

          <div className="cta-group intro" style={{ '--d': `${320 + words * 55}ms` }}>
            <a className="btn btn-primary" href={PHONE.href}>
              Chiama {PHONE.display}
            </a>
            <ExternalLink className="btn btn-ghost" href={MAPS_URL}>
              Indicazioni stradali
            </ExternalLink>
          </div>

          <p className="rating-line intro" style={{ '--d': `${420 + words * 55}ms` }}>
            <strong>4,9 su 5</strong> · {RATING.count} recensioni su Google
          </p>
        </div>

        <figure className="hero-media">
          <div className="hero-frame" ref={mediaRef}>
            <img
              src="/assets/img/sala-prove.jpg"
              width="530"
              height="529"
              alt="La sala prove del CFM: pareti fonoassorbenti nere, pannelli in legno, strisce di luce LED e una batteria al centro."
              fetchPriority="high"
            />
          </div>
          <figcaption className="intro" style={{ '--d': '900ms' }}>
            La sala prove di Via Montepellegrino
          </figcaption>
        </figure>
      </div>
    </section>
  );
}
