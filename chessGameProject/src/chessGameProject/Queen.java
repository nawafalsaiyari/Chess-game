package chessGameProject;

public class Queen extends Piece{
	public Queen (Color c) {
		super(c);
		value = 9;
		first=true;
	}
	public boolean legalMove(Piece[][] board, Position from, Position to) {
		return(canLandOn(board,from,to)&&(
				/*rook movement */
				isStraightLine(from, to)
				&& isNotBlockedInAStraightLine(board,from,to)
				||
				/*Bishop movement*/
				isDiagonalPath(from,to) 
				&& isNotBlockedDiagonaly(board,from,to))
				);
				
	}
	public String toString() {
		return(this.color == Color.WHITE)? "Q":"q";
	}
}
