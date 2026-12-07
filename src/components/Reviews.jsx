import { RATING, REVIEWS, REVIEWS_URL } from '../data.js';
import { useCountUp, useInView } from '../motion.js';
import ExternalLink from './ExternalLink.jsx';
import Reveal from './Reveal.jsx';

export default function Reviews() {
  const [scoreRef, inView] = useInView();
  const value = useCountUp(RATING.value, inView);

  return (
    <section className="section section-paper" id="recensioni" aria-labelledby="recensioni-titolo">
      <div className="container">
        <header className="section-head split-head">
          <Reveal>
            <p className="eyebrow">Recensioni</p>
            <h2 id="recensioni-titolo">Cosa dicono gli allievi</h2>
          </Reveal>
          <p className="score" ref={scoreRef}>
            <span className="score-num" aria-hidden="true">
              {value.toFixed(1).replace('.', ',')}
            </span>
            <span className="score-meta">
              <span className={`stars stars-fill${inView ? ' is-in' : ''}`} aria-hidden="true">
                ★★★★★
              </span>
              <span>
                <span className="visually-hidden">Valutazione 4,9 su 5, </span>
                {RATING.count} recensioni su Google
              </span>
            </span>
          </p>
        </header>

        <div className="reviews">
          {REVIEWS.map((r, i) => (
            <Reveal as="blockquote" className="review" key={r.author} delay={i * 140}>
              <p>“{r.text}”</p>
              <footer>
                {r.author}{' '}
                <span className="stars" role="img" aria-label="5 stelle su 5">
                  ★★★★★
                </span>
              </footer>
            </Reveal>
          ))}
        </div>

        <p className="reviews-link">
          <ExternalLink className="arrow-link" href={REVIEWS_URL}>
            Leggi tutte le recensioni su Google
          </ExternalLink>
        </p>
      </div>
    </section>
  );
}
