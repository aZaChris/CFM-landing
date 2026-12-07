import Reveal from './Reveal.jsx';

export default function Rsl() {
  return (
    <section className="section section-night" aria-labelledby="rsl-titolo">
      <div className="container rsl-grid">
        <Reveal>
          <p className="eyebrow">Certificazioni</p>
          <h2 id="rsl-titolo">Centro autorizzato RSL&nbsp;Rockschool per la Sicilia</h2>
        </Reveal>
        <Reveal delay={150}>
          <p className="lead">
            Qui puoi preparare e sostenere gli esami RSL Rockschool, l'ente britannico che certifica la preparazione
            degli studenti di musica con diplomi riconosciuti a livello internazionale.
          </p>
          <p className="muted">Un modo concreto per misurare i progressi, grado dopo grado.</p>
        </Reveal>
      </div>
    </section>
  );
}
