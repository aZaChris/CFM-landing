import { useState } from 'react';
import { COURSES } from '../data.js';

/** Nastro scorrevole con i corsi. Decorativo: il contenuto è ripetuto nella sezione Corsi. */
export default function Marquee() {
  const [paused, setPaused] = useState(false);
  const items = [...COURSES, 'Sala prove', 'Studio di registrazione', 'Esami RSL Rockschool'];

  return (
    <div className={`marquee${paused ? ' is-paused' : ''}`}>
      <div className="marquee-track" aria-hidden="true">
        {[0, 1].map((copy) => (
          <ul className="marquee-list" key={copy}>
            {items.map((label) => (
              <li key={label}>{label}</li>
            ))}
          </ul>
        ))}
      </div>
      <button type="button" className="marquee-toggle" aria-pressed={paused} onClick={() => setPaused((p) => !p)}>
        {paused ? 'Riprendi' : 'Pausa'}
        <span className="visually-hidden"> animazione del nastro</span>
      </button>
    </div>
  );
}
