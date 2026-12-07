import { SPACES } from '../data.js';
import Reveal from './Reveal.jsx';

export default function Spaces() {
  return (
    <section className="section" id="spazi" aria-labelledby="spazi-titolo">
      <div className="container">
        <Reveal as="header" className="section-head">
          <p className="eyebrow">Gli spazi</p>
          <h2 id="spazi-titolo">Aule, sala prove e studio di registrazione</h2>
        </Reveal>

        <div className="bento">
          {SPACES.map((s, i) => (
            <Reveal as="figure" key={s.src} className={`tile${s.wide ? ' tile-wide' : ''}`} delay={(i % 2) * 120}>
              <div className="tile-frame">
                <img src={s.src} width={s.width} height={s.height} loading="lazy" alt={s.alt} />
              </div>
              <figcaption>
                <strong>{s.title}</strong> {s.text}
              </figcaption>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}
