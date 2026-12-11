"""Original devotional prompts; no network or AI service required."""
REFLECTIONS = {
'eucharist': 'It is easy to approach faith as another task to complete. The Eucharist invites us instead to receive Christ himself, with gratitude and reverence. Before your next Mass, take a moment to prepare your heart for that encounter.',
'mary': 'Mary teaches us that holiness begins with openness to God, not with having every answer. Her life points us toward her Son. Where might we imitate her trust today?',
'church': 'Faith is not meant to be lived in isolation. Christ gathers us into his Church, where we receive the sacraments and learn to bear one another’s burdens. Consider how you can serve your parish this week.',
'confession': 'We do not need to hide our failures from God. In the sacrament of Reconciliation, Christ offers forgiveness and invites us to begin again. Make room for an honest examination of conscience today.',
'faith_works': 'God’s grace is a gift, not something we earn. Yet living faith calls us to respond in love. What small act of mercy could make your faith visible today?',
'advent': 'Advent asks us to make room for Christ amid the noise of ordinary life. The Church teaches us to wait with hope, remembering his first coming and looking toward his return. What distraction could you set aside for prayer today?',
'christmas': 'The Incarnation reminds us that God draws near to humanity in humility. Let the joy of Christ’s birth shape the way we welcome and care for others today.',
'lent': 'Lent is an invitation to conversion rather than a contest in self-denial. Through prayer, fasting and almsgiving, we learn to turn our hearts toward God. Choose one concrete act of repentance today.',
'easter': 'The Resurrection gives Christian hope its foundation. Even when suffering remains, death does not have the final word. Bring one fear before the risen Christ in prayer today.',
'pentecost': 'The Holy Spirit strengthens the Church and calls each of us toward holiness. Rather than relying only on our own plans, ask the Spirit for wisdom and courage today.',
'hope': 'Christian hope is not the promise of an easy life. It is confidence in God’s faithfulness even when we cannot see the way forward. Bring your worries to Christ in prayer, and consider how the sacraments can sustain you.',
'prayer': 'Prayer is not merely a way to ask for things. It is a relationship with God that shapes our desires and teaches us to listen. Set aside a few quiet minutes today to pray with Scripture.',
'mercy': 'Receiving God’s mercy challenges us to extend mercy to others. Forgiveness does not require ignoring injustice, but it does invite us away from vengeance. Ask Christ for the grace to take one step toward mercy today.',
'charity': 'Catholic life calls us to love God and our neighbor in concrete ways. A quiet act of service can be a real response to grace. Who needs your attention or help today?',
'baptism': 'Baptism joins us to Christ and begins a life of grace in his Church. Remember that our identity is not measured by worldly success. Renew your commitment to live as a disciple today.',
'anointing': 'The Church accompanies the sick through prayer and the sacrament of Anointing. Suffering need not be faced alone. Consider reaching out to someone who is ill or isolated today.',
'marriage': 'Christian marriage calls spouses to faithful, self-giving love sustained by grace. Ordinary acts of patience and service matter. Pray for married couples and families today.',
'saints': 'The communion of saints reminds us that holiness is a shared calling. We can ask the saints to pray for us as we seek to follow Christ. Choose a saint whose example encourages you today.',
'prayer_dead': 'Catholics pray for the departed in hope of God’s mercy. Love does not end at death. Offer a prayer today for those who have died, especially those who have no one to remember them.',
 'tradition': 'The apostolic faith is handed on through Sacred Scripture and Sacred Tradition. We receive it as a gift rather than inventing it anew. Take time to learn something about the faith the Church has preserved.',
 'faith': 'Faith invites us to entrust ourselves to God even when understanding is incomplete. Ask for the grace to respond to him with both trust and action today.',
 'perseverance': 'Growth in holiness often happens through small, faithful choices rather than dramatic victories. Ask God for the grace to persevere in the duties of today.',
 'family': 'The family is a place where love, patience and forgiveness can become daily habits. Consider one practical way to honor and care for those entrusted to you.',
 'holiness': 'Holiness is a response to God’s grace, not a performance for others. Ask Christ to purify your intentions and help you love with an undivided heart.',
 'peace': 'Christian peace calls us toward reconciliation and justice, not indifference. Ask God to help you become a peacemaker in one difficult relationship today.',
}
SPECIFIC = {'John 6:35': 'We spend so much of our lives seeking fulfillment in things that cannot satisfy the deepest hunger of the heart. Christ offers himself as the bread of life. As Catholics, we encounter this gift in a profound way in the Eucharist. What are we hungry for today, and are we making room for Christ?', 'Isaiah 9:6': 'Isaiah’s promise of a child invites us to reflect on the surprising humility of God’s saving work. Christians see its fulfillment in Christ. In Advent, we can prepare for him not by making everything perfect, but by making room for prayer and love.', 'Matthew 11:28': 'We can become so accustomed to carrying our burdens that we forget to bring them to Christ. His invitation to rest is not a promise that every difficulty disappears. It is a call to trust him. Take a moment today to lay your worries before him in prayer.'}
# Original pastoral applications, paired only with the matching theme.
APPLICATIONS = {
'eucharist': ['Prepare for Mass by reconciling with someone you have offended.', 'Spend a few minutes in thanksgiving after Communion.', 'Make a spiritual communion when you cannot attend Mass.'],
'mary': ['Pray a decade of the Rosary while contemplating Christ’s life.', 'Imitate Mary’s attentiveness by listening without interrupting.', 'Bring an intention to Mary’s intercession and entrust it to Christ.'],
'church': ['Pray for your parish priest and those preparing for the sacraments.', 'Welcome someone who feels out of place at church.', 'Offer your time to a parish ministry without seeking recognition.'],
'confession': ['Examine your conscience without making excuses or losing hope.', 'Consider arranging a time to receive Reconciliation.', 'Make amends for a wrong where it is possible and safe.'],
'faith_works': ['Let your prayer lead to a concrete act of generosity.', 'Serve someone who cannot repay you.', 'Ask whether your daily decisions reflect the faith you profess.'],
'advent': ['Make a quiet space for prayer before the day becomes busy.', 'Pray for someone who is waiting for difficult news.', 'Prepare for Christmas with an act of charity rather than another purchase.'],
'christmas': ['Give your attention to someone who feels forgotten.', 'Contemplate the humility of the Nativity in prayer.', 'Welcome a lonely person into your celebration where possible.'],
'lent': ['Offer a modest voluntary sacrifice and use the time for prayer.', 'Give something to a person in need without announcing it.', 'Examine a habit that keeps you from loving God and neighbor.'],
'easter': ['Renew your baptismal commitment to follow Christ.', 'Pray for someone grieving, without minimizing their sorrow.', 'Give thanks for an opportunity to begin again.'],
'pentecost': ['Ask the Holy Spirit for counsel before a difficult decision.', 'Pray for unity among Christians.', 'Use one of your gifts to serve another person.'],
'hope': ['Name a fear before God without demanding an immediate answer.', 'Offer encouragement to someone facing uncertainty.', 'Remember a promise of Christ when discouragement returns.'],
'prayer': ['Read the surrounding chapter before sitting in silent prayer.', 'Pray for someone whose needs you often overlook.', 'End the day by thanking God for one ordinary gift.'],
'mercy': ['Pray for the grace to release resentment while maintaining necessary boundaries.', 'Apologize for a hurt you have caused.', 'Offer patience to someone who has made an honest mistake.'],
'charity': ['Give practical help to someone who is struggling.', 'Listen to a person without rushing to solve their problems.', 'Share something you value with someone in need.'],
'baptism': ['Make the sign of the cross slowly and remember your baptism.', 'Pray for those preparing to enter the Church.', 'Reject a habit that contradicts your baptismal promises.'],
'anointing': ['Offer to help a sick neighbor with an ordinary task.', 'Pray for caregivers and those living with chronic illness.', 'Encourage a seriously ill Catholic who desires it to contact a priest.'],
'marriage': ['Pray for your spouse or for a couple facing difficulties.', 'Choose a small act of service rather than keeping score.', 'Listen with patience during a disagreement.'],
'saints': ['Read about a saint whose virtue challenges you.', 'Ask a saint to intercede for someone in need.', 'Practice a hidden act of charity in imitation of the saints.'],
'prayer_dead': ['Remember a deceased loved one in your prayers.', 'Pray for the forgotten dead.', 'Consider requesting a Mass intention for someone who has died.'],
 'tradition': ['Read a relevant passage of the Catechism alongside Scripture.', 'Learn why the Church celebrates a particular sacrament.', 'Share a practice of faith with your family through example.'],
 'faith': ['Bring an honest question to God in prayer.', 'Read a Gospel passage before making a difficult choice.', 'Take a small faithful action even when certainty is unavailable.'],
 'perseverance': ['Return to a neglected duty with patience.', 'Ask for help rather than trying to carry every burden alone.', 'Begin again after a setback without despising small progress.'],
 'family': ['Give a family member your undivided attention.', 'Pray together briefly before a meal.', 'Repair a small misunderstanding with kindness.'],
 'holiness': ['Examine the intention behind one ordinary decision.', 'Choose honesty when a shortcut would be easier.', 'Offer an unnoticed duty to God.'],
 'peace': ['Refuse to pass along a harmful rumor.', 'Listen fairly to someone with whom you disagree.', 'Seek a just resolution rather than a personal victory.'],
}
# Additional passage-specific interpretations.
SPECIFIC.update({
'Matthew 16:18': 'Christ’s promise to build his Church on Peter reminds us that the Church rests on his initiative, not our own perfection. Catholics see here a foundation for Peter’s distinctive ministry of unity. Pray for the pope and for the holiness of the whole Church.',
'Luke 1:38': 'Mary’s consent shows that grace does not erase human freedom. Her willingness to receive God’s plan is a model of discipleship. We may not understand every consequence of saying yes to God, but we can begin with the duty before us.',
'John 2:5': 'At Cana, Mary directs attention away from herself and toward Jesus. Catholic devotion to Mary is meant to lead us to her Son. Consider one instruction of Christ that you have been reluctant to follow.',
'John 20:23': 'The risen Christ entrusts a ministry of forgiveness to his apostles. Catholics recognize in this commission a foundation for sacramental Reconciliation. Rather than allowing shame to keep us distant from God, we can approach his mercy with repentance.',
'James 2:17': 'James challenges a faith that remains merely verbal. Catholic teaching holds that grace comes first, yet our response must become visible in love. Let one concrete work of mercy express what you believe today.',
'2 Maccabees 12:46': 'This passage witnesses to prayer for the dead in hope of resurrection. Catholics continue that practice, entrusting the departed to God’s mercy rather than presuming to know their final state. Remember someone who has died in your prayer today.',
'Luke 2:19': 'Mary does not rush past the mystery unfolding before her. She treasures and ponders it. Her example invites us to practice contemplative prayer, allowing the meaning of God’s work to deepen rather than demanding instant understanding.',
'Matthew 5:9': 'The beatitude of the peacemakers calls us beyond merely avoiding conflict. Christian peace involves truth, justice and charity. Consider where a patient conversation could help repair a relationship without overlooking wrongdoing.',
'Romans 6:4': 'Paul describes baptism as participation in Christ’s death and new life. The sacrament is not simply a public declaration; it calls us to live the grace we have received. Ask what old habit you can leave behind today.',
'John 11:25': 'Jesus speaks to Martha in the midst of grief, offering himself as the resurrection and the life. Christian hope does not forbid mourning. It gives us a reason to entrust even our deepest losses to Christ.',
'Matthew 25:40': 'Christ identifies himself with those in need. Catholic works of mercy make this teaching concrete: the vulnerable are not interruptions to our spiritual life. Consider how you can serve Christ in a person who needs help today.',
'1 Corinthians 10:16': 'Paul connects the Eucharistic cup and bread with participation in Christ. Communion is not merely a private spiritual moment; it also binds us to the Church. Pray for unity and approach the sacrament with reverence.',
'Luke 23:43': 'The promise Jesus makes to the repentant criminal reveals the depth of divine mercy. No past failure makes repentance pointless. Let this passage encourage an honest return to God rather than despair or presumption.',
'Philippians 4:6': 'Paul invites us to bring our concerns to God with thanksgiving. Prayer does not require pretending that anxiety has disappeared. It offers a way to entrust our needs to Christ while receiving help and carrying out our responsibilities.',
'Exodus 3:14': 'God reveals himself to Moses as the One who is. Catholic faith understands God as the source of all existence, not one creature among others. Let this mystery lead you toward reverence rather than the desire to control every outcome.',
})
import hashlib

def reflection(ref, theme):
    if ref in SPECIFIC:
        return SPECIFIC[ref]
    if theme not in REFLECTIONS:
        return 'Read the surrounding passage slowly before drawing a conclusion. In lectio divina, Catholics listen to Scripture, respond in prayer and allow God’s word to shape daily life. Bring what you discover before Christ in prayer.'
    base = REFLECTIONS[theme]
    # Keep the original theological meditation; replace its final application.
    import re
    sentences = re.split(r'(?<=[.!?]) +', base)
    options = APPLICATIONS[theme]
    index = int(hashlib.sha256(ref.encode()).hexdigest(), 16) % len(options)
    return ' '.join(sentences[:-1] + [options[index]])
